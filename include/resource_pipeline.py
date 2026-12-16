# -*- coding: utf-8 -*-
from __future__ import print_function

"""Selective, resumable read-only WoT resource extraction and decoding.

The game installation is a read-only source. Each selected loose file or PKG
member is first copied and verified under project-local res/, then staged in
TEMP for decoding. TEMP copies are removed only after the decoded artifact and
its indexed wotdata record have been saved successfully.
Python 2.7 compatible.
"""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import zlib
import traceback
import xml.etree.ElementTree as ET

from client_map_worker import remove_temp_copy
from resource_copy_worker import copy_resource_candidate

from model_catalog_worker import build_model_catalog
from research_exclusions import is_excluded_vfs_path
try:
    from entity_def_worker import (analyze_entity_definition,
                                   analyze_entities_registry)
except Exception:
    analyze_entity_definition = None
    analyze_entities_registry = None

try:
    from packed_section_worker import run_task as run_packed_section_task
except Exception:
    run_packed_section_task = None

SUPPORTED_BINARY = {
    '.dds': 'dds_worker.py',
    '.model': 'model_worker.py',
    '.visual_processed': 'visual_processed_worker.py',
    '.primitives_processed': 'primitives_processed_worker.py',
    '.xml_processed': 'packed_section_worker.py'
}
SUPPORTED_TEXT = set([
    '.xml', '.visual', '.gui', '.def', '.mfm', '.fx', '.hlsl', '.vsh', '.psh',
    '.shader', '.json', '.txt', '.ini'
])
def _configured_limit(key, default):
    try:
        config_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   'config.json')
        with open(config_path, 'rb') as stream:
            config = json.loads(stream.read().decode('utf-8'))
        value = int(config.get('research', {}).get(key, default))
        return value if value > 0 else default
    except Exception:
        return default


MAX_RESOURCE_BYTES = _configured_limit(
    'max_resource_bytes', 256 * 1024 * 1024)
MAX_TEXT_BYTES = _configured_limit(
    'max_text_resource_bytes', 16 * 1024 * 1024)
MAX_ITEMS_PER_RUN = None
RESOURCE_PIPELINE_VERSION = 12
FLUSH_EVERY = 20


def _text(value):
    if value is None:
        return ''
    try:
        if isinstance(value, bytes):
            return value.decode('utf-8', 'replace')
    except Exception:
        pass
    try:
        return unicode(value)
    except NameError:
        return str(value)
    except Exception:
        return repr(value)


def _hash(value):
    return hashlib.sha1(_text(value).encode('utf-8', 'replace')).hexdigest()


def _inside(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _assert_outside_client(client_root, path, label):
    if not path:
        raise ValueError('%s path is required.' % label)
    if _inside(client_root, path):
        raise ValueError('%s must be outside the original WoT client directory: %s' %
                         (label, path))


def _read_json(path, default=None):
    try:
        with open(path, 'rb') as stream:
            return json.loads(stream.read().decode('utf-8'))
    except Exception:
        return default


def _atomic_json(path, value):
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    temp = path + '.building'
    with open(temp, 'wb') as stream:
        stream.write(json.dumps(value, ensure_ascii=True, sort_keys=True,
                                indent=2).encode('utf-8'))
        stream.flush()
    if os.path.exists(path):
        backup = path + '.previous'
        if os.path.exists(backup):
            os.remove(backup)
        os.rename(path, backup)
        try:
            os.rename(temp, path)
            os.remove(backup)
        except Exception:
            if os.path.exists(backup) and not os.path.exists(path):
                os.rename(backup, path)
            raise
    else:
        os.rename(temp, path)


def _safe_output(root, relative):
    relative = relative.replace('\\', '/').strip('/')
    parts = relative.split('/')
    if not relative or any(part in ('', '.', '..') for part in parts):
        raise ValueError('Unsafe output path')
    root = os.path.realpath(os.path.abspath(root))
    target = os.path.realpath(os.path.join(root, *parts))
    if target != root and not target.startswith(root.rstrip(os.sep) + os.sep):
        raise ValueError('Output path escaped wotdata')
    return target


def _package_temp_target(package_relative, temp_root):
    import re
    package_name = os.path.basename(package_relative.replace(chr(92), '/'))
    safe_name = re.sub(r'[^A-Za-z0-9_.-]', '_', package_name)
    package_key = hashlib.sha1(package_relative.encode('utf-8')).hexdigest()[:12]
    return os.path.join(os.path.realpath(temp_root), 'package',
                        package_key + '_' + safe_name)


def _resource_topic(extension, resource_id):
    return 'Resources.' + extension.lstrip('.').replace('.', '_') + '.' + resource_id[:2]


def _candidate_id(row):
    return _hash('|'.join([
        _text(row.get('virtual_path')),
        _text(row.get('source_type')),
        _text(row.get('package_path')),
        _text(row.get('member_path'))
    ]))


def _load_candidates(map_paths):
    """Load every virtual-map shard and normalize both loose and PKG records."""
    if not isinstance(map_paths, (list, tuple)):
        map_paths = [map_paths]
    candidates = []
    seen = set()
    for map_path in map_paths:
        with open(map_path, 'rb') as stream:
            for raw in stream:
                if not raw.strip():
                    continue
                row = json.loads(raw.decode('utf-8'))
                source_type = _text(row.get('source_type')).lower()
                if source_type == 'package':
                    virtual_path = (row.get('member_path') or
                                    row.get('virtual_path') or
                                    row.get('source_path') or '')
                else:
                    virtual_path = (row.get('source_path') or
                                    row.get('virtual_path') or
                                    row.get('member_path') or '')
                virtual_path = _text(virtual_path).replace(chr(92), '/').strip('/')
                if not virtual_path or is_excluded_vfs_path(virtual_path):
                    continue
                extension = os.path.splitext(virtual_path)[1].lower()
                if extension not in SUPPORTED_BINARY and extension not in SUPPORTED_TEXT:
                    continue
                row['virtual_path'] = virtual_path
                row['extension'] = extension
                row['id'] = _candidate_id(row)
                if row['id'] in seen:
                    continue
                seen.add(row['id'])
                candidates.append(row)

    def research_priority(row):
        path = _text(row.get('virtual_path')).replace(chr(92), '/').lower()
        extension = _text(row.get('extension')).lower()
        if extension == '.def' or path.endswith('/entities.xml') or '/entity_defs/' in ('/' + path.strip('/') + '/'):
            return 0
        if '/vehicles/' in ('/' + path.strip('/') + '/') or '/items/' in ('/' + path.strip('/') + '/'):
            return 1
        if '/maps/' in ('/' + path.strip('/') + '/') or '/spaces/' in ('/' + path.strip('/') + '/'):
            return 2
        if extension in ('.xml', '.xml_processed', '.visual', '.gui',
                         '.json', '.ini', '.txt', '.mfm'):
            return 3
        if extension in ('.model', '.visual_processed', '.primitives_processed'):
            return 4
        if extension in ('.dds', '.fx', '.hlsl', '.vsh', '.psh', '.shader'):
            return 5
        if '/gui/' in ('/' + path.strip('/') + '/'):
            return 6
        if '/sound/' in ('/' + path.strip('/') + '/') or '/audio/' in ('/' + path.strip('/') + '/'):
            return 7
        if '/particles/' in ('/' + path.strip('/') + '/') or '/effects/' in ('/' + path.strip('/') + '/'):
            return 8
        return 9

    # Read high-level contracts and structured text before large binary assets.
    for row in candidates:
        row['_research_layer'] = research_priority(row)
    # Keep one effective VFS resource per logical path; loose files win ties,
    # matching the project-res copy policy and avoiding duplicate decoding.
    candidates.sort(key=lambda row: (
        research_priority(row),
        0 if _text(row.get('source_type')).lower() != 'package' else 1,
        _text(row.get('virtual_path')).lower(),
        _text(row.get('package_path')).lower()))
    unique_by_path = {}
    unique = []
    for row in candidates:
        logical_path = _text(row.get('virtual_path')).replace(chr(92), '/').lower()
        existing = unique_by_path.get(logical_path)
        if existing is None:
            row['source_aliases'] = []
            row['source_variant_conflict'] = False
            unique_by_path[logical_path] = row
            unique.append(row)
            continue
        alias = {
            'source_type': _text(row.get('source_type')),
            'package_path': _text(row.get('package_path')),
            'member_path': _text(row.get('member_path')),
            'size_bytes': int(row.get('size_bytes', 0) or 0),
            'crc32': _text(row.get('crc32')).lower(),
            'encrypted': bool(row.get('encrypted'))
        }
        existing.setdefault('source_aliases', []).append(alias)
        primary_size = int(existing.get('size_bytes', 0) or 0)
        alias_size = alias['size_bytes']
        primary_crc = _text(existing.get('crc32')).lower()
        if (primary_size and alias_size and primary_size != alias_size) or (
                primary_crc and alias['crc32'] and primary_crc != alias['crc32']):
            existing['source_variant_conflict'] = True
    return unique

def _worker_decode(worker_path, source_path, output_path, python_exe,
                   temp_root=None, client_root=None):
    request_data = {
        'operation': 'decode',
        'input_path': source_path,
        'output_path': output_path
    }
    if temp_root:
        request_data['temp_root'] = temp_root
    if client_root:
        request_data['client_root'] = client_root
    request = json.dumps(request_data)
    executable = python_exe if python_exe and os.path.isfile(python_exe) else sys.executable
    process = subprocess.Popen(
        [executable, worker_path, '--stdio'],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    stdout, stderr = process.communicate(request.encode('utf-8'))
    is_pyc_worker = worker_path.lower().endswith('pyc_decompiler_worker.py')
    if process.returncode != 0 and not (is_pyc_worker and process.returncode == 2):
        raise RuntimeError('Decoder failed (%s): %s %s' % (
            process.returncode, _text(stdout)[-1000:], _text(stderr)[-1000:]))
    result = json.loads(stdout.decode('utf-8'))
    if result.get('status') == 'unsupported':
        return result, None
    if result.get('status') != 'success' or not os.path.isfile(output_path):
        raise RuntimeError('Decoder did not produce a verified output: %s' %
                           _text(result.get('message')))
    if is_pyc_worker:
        with open(output_path, 'rb') as stream:
            decoded = {'decompiled_text_bytes': len(stream.read())}
    else:
        with open(output_path, 'rb') as stream:
            decoded = json.loads(stream.read().decode('utf-8'))
    return result, decoded


def _decode_text(source_path, extension):
    with open(source_path, 'rb') as stream:
        raw = stream.read(MAX_TEXT_BYTES + 1)
    if len(raw) > MAX_TEXT_BYTES:
        raise ValueError('Text resource exceeds the %d-byte inspection limit' % MAX_TEXT_BYTES)
    try:
        value = raw.decode('utf-8-sig')
        encoding = 'utf-8'
    except Exception:
        try:
            value = raw.decode('cp1252')
            encoding = 'cp1252'
        except Exception:
            value = raw.decode('latin-1')
            encoding = 'latin-1'
    summary = {'encoding': encoding, 'character_count': len(value),
               'line_count': value.count('\n') + 1}
    if extension in ('.xml', '.visual', '.gui', '.def', '.mfm', '.xml_processed'):
        try:
            root = ET.fromstring(value.encode('utf-8'))
            counts = {}
            for node in root.iter():
                counts[node.tag] = counts.get(node.tag, 0) + 1
            summary.update({'xml_valid': True, 'root_tag': root.tag,
                            'element_count': sum(counts.values()),
                            'tag_counts': counts})
        except Exception as exc:
            summary.update({'xml_valid': False, 'xml_error': _text(exc)[:500]})
    elif extension == '.json':
        try:
            parsed = json.loads(value)
            summary.update({'json_valid': True, 'json_root_type': type(parsed).__name__})
        except Exception as exc:
            summary.update({'json_valid': False, 'json_error': _text(exc)[:500]})
    return value, summary, raw


def _save_text_artifact(output_path, value):
    parent = os.path.dirname(output_path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    temp = output_path + '.building'
    with open(temp, 'wb') as stream:
        stream.write(value.encode('utf-8', 'replace'))
        stream.flush()
    if os.path.exists(output_path):
        os.remove(output_path)
    os.rename(temp, output_path)


def run_resource_pipeline(client_root, client_maps_dir, temp_root, wotdata_root,
                          include_dir, store, python_exe, stop_event=None,
                          progress_callback=None, max_items=MAX_ITEMS_PER_RUN,
                          runtime_resources=None, project_res_root=None, full_scan=False,
                          dispatcher=None):
    """Copy selected resources into project res, then inspect only those copies."""
    client_root = os.path.realpath(os.path.abspath(client_root))
    temp_root = os.path.realpath(os.path.abspath(temp_root))
    wotdata_root = os.path.realpath(os.path.abspath(wotdata_root))
    client_maps_dir = os.path.realpath(os.path.abspath(client_maps_dir))
    if project_res_root is None:
        project_res_root = os.path.join(temp_root, 'resource_copies')
    project_res_root = os.path.realpath(os.path.abspath(project_res_root))
    protected_res_root = os.path.realpath(os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'res'))
    if (_inside(protected_res_root, project_res_root) or
            _inside(project_res_root, protected_res_root)):
        raise ValueError('The application res source tree is read-only; use TEMP/resource_copies for staging.')
    if not os.path.isdir(client_root):
        raise IOError('Selected game client folder does not exist: %s' % client_root)
    _assert_outside_client(client_root, temp_root, 'TEMP workspace')
    _assert_outside_client(client_root, wotdata_root, 'Knowledge output')
    _assert_outside_client(client_root, client_maps_dir, 'Client resource maps')
    _assert_outside_client(client_root, project_res_root, 'Project-local res copy')
    if not os.path.isdir(project_res_root):
        os.makedirs(project_res_root)
    try:
        from research_guidance import load_research_guidance
        research_guidance = load_research_guidance(wotdata_root)
    except Exception:
        research_guidance = {'schema_version': 0,
                             'resource_research_method': []}
    guidance_version = research_guidance.get('schema_version', 0)
    try:
        from dictionary_worker import ClientDictionaries
        dictionaries = ClientDictionaries(wotdata_root)
    except Exception:
        dictionaries = None
    runtime_context = research_guidance.get('runtime_api_context', {})
    runtime_context_modules = [
        item.get('module') for item in runtime_context.get('modules', [])
        if isinstance(item, dict) and item.get('module')
    ]
    if progress_callback is not None:
        progress_callback(0, 0, 'Research guidance',
                          'Loaded research policy version %s with %d runtime API modules.' % (guidance_version, len(runtime_context_modules)))
    manifest_path = os.path.join(client_maps_dir, 'client_map_manifest.json')
    manifest = _read_json(manifest_path, {})
    if (not manifest or not manifest.get('complete', False) or
            os.path.isfile(os.path.join(client_maps_dir, 'client_map_incomplete.json')) or
            os.path.normcase(os.path.realpath(manifest.get('client_root', ''))) !=
            os.path.normcase(os.path.realpath(client_root))):
        raise RuntimeError('A current client resource map is required for this installation.')
    if int(manifest.get('schema_version', 0) or 0) < 2:
        raise RuntimeError('Client resource map is outdated; run Scan res again to apply current exclusions and project-copy support.')
    virtual_names = manifest.get('virtual_maps') or [manifest.get('virtual_map', '')]
    virtual_names = [_text(name) for name in virtual_names if name]
    if not virtual_names:
        raise RuntimeError('Client map manifest does not list any virtual-map shards.')
    map_paths = []
    for virtual_name in virtual_names:
        if os.path.basename(virtual_name) != virtual_name:
            raise RuntimeError('Client map manifest contains an unsafe virtual-map path.')
        map_path = os.path.join(client_maps_dir, virtual_name)
        if not os.path.isfile(map_path):
            raise IOError('Virtual resource map shard is missing: ' + map_path)
        map_paths.append(map_path)

    # Build a model catalog before detailed processing so dependencies and
    # model-family relationships remain discoverable even if a decoder fails.
    build_model_catalog(client_maps_dir, wotdata_root, runtime_resources)

    checkpoint_dir = os.path.join(wotdata_root, '_system', 'checkpoints')
    if not os.path.isdir(checkpoint_dir):
        os.makedirs(checkpoint_dir)
    checkpoint_path = os.path.join(checkpoint_dir, 'resource_scan.json')
    shard_signature = '|'.join(
        '%s:%s' % (os.path.basename(path), os.path.getsize(path))
        for path in map_paths)
    supported_signature = ','.join(sorted(
        list(SUPPORTED_BINARY.keys()) + list(SUPPORTED_TEXT)))
    map_signature = _hash('%s|%s|%s|%s' % (
        manifest.get('created_utc'), manifest.get('virtual_candidate_count'),
        shard_signature, supported_signature + '|v%s|limits:%s:%s' % (
            RESOURCE_PIPELINE_VERSION, MAX_RESOURCE_BYTES, MAX_TEXT_BYTES)))
    state = _read_json(checkpoint_path, {})
    if int(state.get('pipeline_version', 0) or 0) < RESOURCE_PIPELINE_VERSION:
        purge = getattr(store, 'purge_resource_extensions', None)
        if callable(purge):
            purge(['.py', '.pyc'])
    if (full_scan or state.get('map_signature') != map_signature or
            state.get('pipeline_version') != RESOURCE_PIPELINE_VERSION or
            not isinstance(state.get('pending'), list)):
        candidates = _load_candidates(map_paths)
        state = {'schema_version': 2, 'pipeline_version': RESOURCE_PIPELINE_VERSION,
                 'map_signature': map_signature,
                 'total_candidates': len(candidates),
                 'pending': candidates, 'completed': [], 'failed': [],
                 'updated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}
        _atomic_json(checkpoint_path, state)

    state['pipeline_version'] = RESOURCE_PIPELINE_VERSION
    state['research_guidance_version'] = guidance_version
    state['runtime_api_context_modules'] = runtime_context_modules
    pending = list(state.get('pending', []))
    completed_ids = set(state.get('completed', []))
    failed_rows = []
    processed = 0
    attempted = 0
    errors = 0
    warnings = 0
    total = len(pending)
    for _row in pending:
        if dispatcher is not None and progress_callback is None:
            _priority = int(_row.get('_research_layer', 9) or 0)
            _scope = 'contracts' if _priority == 0 else 'resources'
            _level = 0 if _priority == 0 else _priority
            dispatcher.record_dispatch(_scope, _level,
                'resource.item:' + _text(_row.get('virtual_path')),
                'DISCOVERED', {'path': _text(_row.get('virtual_path')),
                               'extension': _text(_row.get('extension')),
                               'priority': _priority})
        if progress_callback is not None:
            progress_callback(0, total, _text(_row.get('virtual_path')),
                              '__DISCOVERED__')
    output_root = os.path.join(wotdata_root, 'resources')
    decoded_root = os.path.join(output_root, 'decoded')
    text_root = os.path.join(output_root, 'text')
    if not os.path.isdir(decoded_root):
        os.makedirs(decoded_root)
    if not os.path.isdir(text_root):
        os.makedirs(text_root)
    work_root = os.path.join(temp_root, 'resource_work')
    if not os.path.isdir(work_root):
        os.makedirs(work_root)

    for row_index, row in enumerate(pending):
        if stop_event is not None and stop_event.is_set():
            failed_rows.append(row)
            continue
        if max_items is not None and attempted >= max_items:
            failed_rows.append(row)
            continue
        attempted += 1
        resource_id = row.get('id') or _candidate_id(row)
        _priority = int(row.get('_research_layer', 9) or 0)
        _dispatch_scope = 'contracts' if _priority == 0 else 'resources'
        _dispatch_level = 0 if _priority == 0 else _priority
        if dispatcher is not None and not dispatcher.can_start(
                _dispatch_scope, _dispatch_level):
            raise RuntimeError('Resource layer barrier blocked priority %d in %s.' %
                               (_dispatch_level, _dispatch_scope))
        if dispatcher is not None and progress_callback is None:
            dispatcher.record_dispatch(_dispatch_scope, _dispatch_level,
                'resource.item:' + _text(row.get('virtual_path')),
                'INSPECTING', {'path': _text(row.get('virtual_path'))})
        extension = row.get('extension') or os.path.splitext(row.get('virtual_path', ''))[1].lower()
        source_rel = row.get('virtual_path', '')
        source_type = row.get('source_type')
        copy_path = os.path.join(work_root, resource_id + extension)
        output_path = ''
        retry_pending = False
        if progress_callback is not None:
            progress_callback(processed, total, source_rel, '__INSPECTING__')
        try:
            declared_size = int(row.get('size_bytes', 0) or 0)
            if declared_size > MAX_RESOURCE_BYTES or (extension in SUPPORTED_TEXT and declared_size > MAX_TEXT_BYTES):
                record = {'id': resource_id, 'path': source_rel,
                    'kind': 'decoded_resource', 'extension': extension,
                    'status': 'skipped_size_limit', 'source_type': source_type,
                    'research_guidance_version': guidance_version,
                    'runtime_api_context_modules': runtime_context_modules,
                    'source_size_bytes': declared_size, 'artifact_path': '',
                    'summary': 'Skipped before extraction: resource exceeds the safe binary/text processing size limit.',
                    'decoder': 'resource-pipeline'}
                store.save_resource_artifact(_resource_topic(extension, resource_id), record, update_index=False)
                completed_ids.add(resource_id)
                processed += 1
                warnings += 1
                if progress_callback is not None:
                    progress_callback(processed, total, source_rel, record['summary'])
                continue
            if source_type == 'package' and row.get('encrypted'):
                record = {'id': resource_id, 'path': source_rel,
                    'kind': 'decoded_resource', 'extension': extension,
                    'status': 'skipped_encrypted', 'source_type': source_type,
                    'research_guidance_version': guidance_version,
                    'runtime_api_context_modules': runtime_context_modules,
                    'package_path': _text(row.get('package_path')),
                    'source_size_bytes': declared_size, 'artifact_path': '',
                    'summary': 'Encrypted package member is not supported by the safe extraction worker.',
                    'decoder': 'resource-pipeline'}
                store.save_resource_artifact(_resource_topic(extension, resource_id), record, update_index=False)
                completed_ids.add(resource_id)
                processed += 1
                warnings += 1
                if progress_callback is not None:
                    progress_callback(processed, total, source_rel, record['summary'])
                continue
            copy_limit = MAX_TEXT_BYTES if extension in SUPPORTED_TEXT else MAX_RESOURCE_BYTES
            copy_result = copy_resource_candidate(
                client_root, row, project_res_root,
                max_bytes=copy_limit, stop_event=stop_event)
            if copy_result.get('status') in ('skipped_size_limit', 'skipped_encrypted'):
                skipped_status = copy_result.get('status')
                record = {'id': resource_id, 'path': source_rel,
                    'kind': 'decoded_resource', 'extension': extension,
                    'status': skipped_status, 'source_type': source_type,
                    'research_guidance_version': guidance_version,
                    'runtime_api_context_modules': runtime_context_modules,
                    'package_path': _text(row.get('package_path')),
                    'source_size_bytes': int(copy_result.get('size', declared_size) or 0),
                    'artifact_path': '',
                    'summary': ('Resource exceeds the configured inspection size limit.'
                                if skipped_status == 'skipped_size_limit' else
                                'Encrypted package member is not supported by the safe extraction worker.'),
                    'decoder': 'resource-pipeline'}
                store.save_resource_artifact(
                    _resource_topic(extension, resource_id), record,
                    update_index=False)
                completed_ids.add(resource_id)
                processed += 1
                warnings += 1
                if progress_callback is not None:
                    progress_callback(processed, total, source_rel, record['summary'])
                continue
            if copy_result.get('status') == 'stopped':
                failed_rows.append(row)
                continue
            if copy_result.get('status') not in ('copied', 'replaced', 'skipped_existing'):
                raise IOError('Project-local resource copy failed: %s' %
                              _text(copy_result.get('status')))
            relative_parts = source_rel.replace(chr(92), '/').strip('/').split('/')
            if not source_rel or any(part in ('', '.', '..') for part in relative_parts):
                raise ValueError('Unsafe project-local resource path: ' + _text(source_rel))
            project_copy_path = os.path.realpath(os.path.join(
                project_res_root, *relative_parts))
            if not _inside(project_res_root, project_copy_path) or not os.path.isfile(project_copy_path):
                raise IOError('Verified project-local resource copy is missing: ' + _text(source_rel))
            with open(project_copy_path, 'rb') as project_stream:
                output = open(copy_path, 'wb')
                try:
                    while True:
                        if stop_event is not None and stop_event.is_set():
                            break
                        chunk = project_stream.read(1024 * 1024)
                        if not chunk:
                            break
                        output.write(chunk)
                finally:
                    output.close()
            if stop_event is not None and stop_event.is_set():
                if os.path.exists(copy_path):
                    os.remove(copy_path)
                failed_rows.append(row)
                continue
            size = os.path.getsize(copy_path)
            if declared_size and size != declared_size:
                raise IOError('Project-local resource copy size differs from the indexed source.')
            if size > MAX_RESOURCE_BYTES:
                raise ValueError('Resource exceeds the %d-byte processing limit' % MAX_RESOURCE_BYTES)
            source_sha = hashlib.sha256()
            source_crc = 0
            with open(copy_path, 'rb') as stream:
                while True:
                    chunk = stream.read(1024 * 1024)
                    if not chunk:
                        break
                    source_sha.update(chunk)
                    source_crc = zlib.crc32(chunk, source_crc)
            digest = source_sha.hexdigest()
            source_crc32 = '%08x' % (source_crc & 0xffffffff)
            for alias in row.get('source_aliases', []):
                alias_crc = _text(alias.get('crc32')).lower()
                if alias_crc and alias_crc != source_crc32:
                    row['source_variant_conflict'] = True
            if row.get('source_variant_conflict'):
                warnings += 1
            if extension in SUPPORTED_BINARY:
                worker_name = SUPPORTED_BINARY[extension]
                worker_path = os.path.join(include_dir, worker_name)
                if not os.path.isfile(worker_path):
                    raise IOError('Required decoder is missing: ' + worker_path)
                is_pyc = extension == '.pyc'
                intermediate = os.path.join(work_root, resource_id +
                    ('.decompiled.py' if is_pyc else '.decoded.json'))
                decoder_name = worker_name
                fallback_used = False
                try:
                    result, decoded = _worker_decode(
                        worker_path, copy_path, intermediate, python_exe,
                        temp_root=work_root, client_root=client_root)
                except Exception as primary_error:
                    if extension not in ('.model', '.visual_processed') or run_packed_section_task is None:
                        raise
                    fallback_intermediate = os.path.join(work_root, resource_id + '.packed.xml')
                    fallback = run_packed_section_task({
                        'operation': 'DECODE', 'source_path': copy_path,
                        'destination_path': fallback_intermediate})
                    if fallback.get('status') != 'SUCCESS' or not os.path.isfile(fallback_intermediate):
                        raise RuntimeError('Primary decoder failed: %s; PackedSection fallback failed: %s' % (
                            _text(primary_error), _text(fallback.get('message'))))
                    ET.parse(fallback_intermediate)
                    output_path = _safe_output(
                        wotdata_root, 'resources/decoded/' + resource_id + '.xml')
                    shutil.copy2(fallback_intermediate, output_path)
                    os.remove(fallback_intermediate)
                    details = fallback.get('details', {})
                    status = 'decoded_xml_fallback'
                    summary = 'PackedSection fallback decoded the resource to validated XML.'
                    decoder_name = 'packed_section_worker.py (fallback)'
                    fallback_used = True
                    result = None
                if not fallback_used:
                    details = result.get('details', {})
                if fallback_used:
                    pass
                elif result.get('status') == 'unsupported':
                    output_path = ''
                    warnings += 1
                    status = 'needs_decompiler'
                    summary = _text(result.get('message'))
                    if is_pyc:
                        # Keep the verified TEMP copy and leave the item pending.
                        # A later Scan can retry after the matching decompiler is installed.
                        retry_pending = True
                        details = dict(details or {})
                        details['temp_copy_retained_for_retry'] = True
                        summary += ' TEMP source copy retained; this resource remains pending for retry.'
                elif is_pyc:
                    output_path = _safe_output(
                        wotdata_root, 'resources/decompiled/' + resource_id + '.py')
                    shutil.copy2(intermediate, output_path)
                    with open(output_path, 'rb') as stream:
                        if not stream.read():
                            raise ValueError('Decompiled Python output is empty')
                    status = 'decompiled'
                    summary = 'Python bytecode statically decompiled with uncompyle2; output was not executed.'
                else:
                    output_path = _safe_output(
                        wotdata_root, 'resources/decoded/' + resource_id + '.json')
                    shutil.copy2(intermediate, output_path)
                    with open(output_path, 'rb') as stream:
                        verified = json.loads(stream.read().decode('utf-8'))
                    if not isinstance(verified, dict):
                        raise ValueError('Decoded JSON root is not an object')
                    status = 'decoded'
                    summary = '%s decoded; %s nodes/sections.' % (
                        extension, details.get('node_count', details.get('section_count', 'unknown')))
                if os.path.isfile(intermediate):
                    os.remove(intermediate)
            else:
                value, details, raw = _decode_text(copy_path, extension)
                output_path = _safe_output(
                    wotdata_root, 'resources/text/' + resource_id + '.txt')
                _save_text_artifact(output_path, value)
                with open(output_path, 'rb') as stream:
                    check = stream.read()
                if not check:
                    raise ValueError('Saved text artifact is empty')
                contract_analysis = None
                if (extension == '.def' and
                        analyze_entity_definition is not None):
                    contract_analysis = analyze_entity_definition(value, source_rel)
                    contract_analysis['source_aliases'] = row.get('source_aliases', [])
                    contract_analysis['source_variant_conflict'] = bool(row.get('source_variant_conflict'))
                elif (extension == '.xml' and
                      os.path.basename(source_rel).lower() == 'entities.xml' and
                      analyze_entities_registry is not None):
                    contract_analysis = analyze_entities_registry(value, source_rel)
                    contract_analysis['source_aliases'] = row.get('source_aliases', [])
                    contract_analysis['source_variant_conflict'] = bool(row.get('source_variant_conflict'))
                if contract_analysis is not None:
                    if contract_analysis.get('parse_status') != 'parsed':
                        warnings += 1
                    contract_counts = contract_analysis.get('counts', {})
                    details['contract_analysis'] = {
                        'contract_type': contract_analysis.get('contract_type'),
                        'parse_status': contract_analysis.get('parse_status'),
                        'entity_name': contract_analysis.get('entity_name', ''),
                        'counts': contract_counts,
                        'section_names': contract_analysis.get('section_names', []),
                        'warnings': contract_analysis.get('warnings', []),
                        'source_alias_count': len(contract_analysis.get('source_aliases', [])),
                        'source_variant_conflict': bool(contract_analysis.get('source_variant_conflict'))}
                    save_contract = getattr(store, 'save_network_contract', None)
                    if callable(save_contract):
                        try:
                            contract_artifact = os.path.relpath(
                                output_path, wotdata_root).replace('\\', '/')
                            save_contract(source_rel, contract_analysis,
                                          contract_artifact, digest)
                        except Exception:
                            details['contract_index_error'] = _text(
                                traceback.format_exc()[-1000:])
                            warnings += 1
                status = 'inspected'
                summary = 'Text resource decoded as %s; %s characters.' % (
                    details.get('encoding'), details.get('character_count'))
                if contract_analysis is not None:
                    summary += ' Structured %s: %s.' % (
                        contract_analysis.get('contract_type'),
                        contract_analysis.get('parse_status'))
            if row.get('source_variant_conflict'):
                status = 'needs_review'
                summary += ' Multiple sources share this logical path with conflicting size/CRC metadata; the preferred source was decoded once.'
            record = {
                'id': resource_id, 'path': source_rel, 'kind': 'decoded_resource',
                'extension': extension, 'status': status,
                'source_type': source_type,
                'package_path': _text(row.get('package_path')),
                'member_path': _text(row.get('member_path')),
                'source_size_bytes': size, 'source_sha256': digest,
                'source_crc32': source_crc32,
                'project_res_copy': source_rel,
                'source_aliases': row.get('source_aliases', []),
                'source_variant_conflict': bool(row.get('source_variant_conflict')),
                'artifact_path': (os.path.relpath(output_path, wotdata_root).replace('\\', '/')
                                  if output_path else ''),
                'summary': summary, 'decoder': decoder_name if extension in SUPPORTED_BINARY else 'text-inspector',
                'research_guidance_version': guidance_version,
                'runtime_api_context_modules': runtime_context_modules,
                'details': details
            }
            topic = _resource_topic(extension, resource_id)
            store.save_resource_artifact(topic, record, update_index=False)
            if dictionaries is not None:
                try:
                    dictionaries.observe_file(extension, source_rel, size,
                        source=source_type or 'client_scan',
                        format_hint=('Python 2.7 bytecode; statically decompiled'
                                     if extension == '.pyc' and status == 'decompiled' else ''))
                    if extension == '.pyc' and status == 'decompiled':
                        dictionaries.observe_type('Python 2.7 bytecode',
                            source='pyc_decompiler_worker', path=source_rel)
                    if status in ('needs_decompiler', 'skipped_encrypted', 'skipped_size_limit'):
                        dictionaries.observe_unknown('resource_format',
                            extension + ' ' + status, summary, source_rel,
                            extension, size)
                except Exception:
                    pass
            if retry_pending:
                failed_rows.append(row)
                if dispatcher is not None and progress_callback is None:
                    dispatcher.record_dispatch(_dispatch_scope, _dispatch_level,
                        'resource.item:' + _text(row.get('virtual_path')),
                        'PARTIAL', {'retry_pending': True})
            else:
                completed_ids.add(resource_id)
                if dispatcher is not None:
                    dispatcher.record_dispatch(_dispatch_scope, _dispatch_level,
                        'resource.item:' + _text(row.get('virtual_path')),
                        'INSPECTED', {'retry_pending': False})
            processed += 1
            # Cleanup is deliberately last: artifact and knowledge metadata are saved.
            # Unsupported .pyc is not a completed job: preserve its TEMP copy for retry.
            if not retry_pending:
                remove_temp_copy(temp_root, copy_path)
            if progress_callback is not None:
                progress_callback(processed, total, source_rel,
                    ('__RETRY_PENDING__:' + _text(summary)
                     if retry_pending else ''))
        except Exception as exc:
            errors += 1
            failed_rows.append(row)
            if dispatcher is not None and progress_callback is None:
                dispatcher.record_dispatch(_dispatch_scope, _dispatch_level,
                    'resource.item:' + _text(row.get('virtual_path')),
                    'ERROR', {'error': _text(exc)[:500]})
            if progress_callback is not None:
                progress_callback(processed, total, source_rel, 'ERROR: ' + _text(exc)[:500])
            try:
                store.save_error_record('RESOURCE_DECODE', source_rel, traceback.format_exc())
            except Exception:
                pass
        if attempted and attempted % FLUSH_EVERY == 0:
            store.flush_index()
            state['pending'] = failed_rows + pending[row_index + 1:]
            state['completed'] = sorted(completed_ids)
            state['failed'] = [item.get('id') for item in failed_rows]
            state['updated_utc'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
            _atomic_json(checkpoint_path, state)

    store.flush_index()
    state['pending'] = failed_rows
    state['completed'] = sorted(completed_ids)
    state['failed'] = [item.get('id') for item in failed_rows]
    state['updated_utc'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    state['last_run_processed'] = processed
    state['last_run_attempted'] = attempted
    state['last_run_errors'] = errors
    state['last_run_warnings'] = warnings
    state['status'] = 'paused' if stop_event is not None and stop_event.is_set() else (
        'pending' if failed_rows else ('complete_with_warnings' if warnings else 'complete'))
    _atomic_json(checkpoint_path, state)
    return {'processed': processed, 'pending': len(failed_rows),
            'errors': errors, 'warnings': warnings,
            'total': state.get('total_candidates', total),
            'status': state['status'], 'checkpoint': checkpoint_path}
