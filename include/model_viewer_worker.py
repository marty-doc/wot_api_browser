# -*- coding: utf-8 -*-
from __future__ import print_function

"""On-demand model inspection and extraction helpers. Python 2.7 compatible.

This module is an independent Model Viewer / Extractor tool, not part of the
knowledge-base research pipeline. It never writes into the WoT installation or
wotdata. Original Game res resources are first copied and verified under
project-local res; decoder staging copies are then placed in TEMP and removed
only after the decoded artifact is saved and validated. Failed TEMP copies are
intentionally retained for diagnosis. Analysis artifacts stay in a dedicated
workspace below temp/model_viewer/ and are not automatically deleted.
"""

import hashlib
import json
import os
import re
import shutil
import traceback

from client_map_worker import remove_temp_copy
from resource_copy_worker import copy_resource_candidate

CORE_WORKERS = {
    '.model': ('model_worker', 'model'),
    '.visual_processed': ('visual_processed_worker', 'visual_processed'),
    '.primitives_processed': ('primitives_processed_worker', 'primitives_processed'),
    '.dds': ('dds_worker', 'dds')
}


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


def _safe_name(value):
    value = _text(value).replace('\\', '/')
    value = value.split('/')[-1]
    value = re.sub(r'[^A-Za-z0-9_.-]+', '_', value)
    return value or 'resource'


def _safe_relative(value):
    value = _text(value).replace('\\', '/').strip('/')
    parts = value.split('/')
    if not value or any(part in ('', '.', '..') for part in parts):
        raise ValueError('Unsafe relative resource path: %s' % value)
    if parts and ':' in parts[0]:
        raise ValueError('Drive-qualified resource path is not allowed')
    return '/'.join(parts)


def _inside(root, path):
    root = os.path.realpath(os.path.abspath(root))
    path = os.path.realpath(os.path.abspath(path))
    return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _source_temp(resource, client_root, temp_root, project_res_root=None):
    source_type = _text(resource.get('source_type', ''))
    virtual_path = _safe_relative(resource.get('path') or resource.get('virtual_path'))
    if source_type not in ('loose', 'local', 'package'):
        raise ValueError('Resource source is not locally extractable: %s' % source_type)
    if project_res_root is None:
        project_res_root = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'res')
    result = copy_resource_candidate(
        client_root, {
            'source_type': source_type,
            'virtual_path': virtual_path,
            'package_path': resource.get('package_path', ''),
            'member_path': resource.get('member_path') or virtual_path
        }, project_res_root)
    if result.get('status') not in ('copied', 'replaced', 'skipped_existing'):
        raise IOError('Could not create verified project-local resource copy: %s' %
                      _text(result.get('status')))
    relative_parts = virtual_path.split('/')
    project_copy = os.path.realpath(os.path.join(
        project_res_root, *relative_parts))
    if not _inside(project_res_root, project_copy) or not os.path.isfile(project_copy):
        raise IOError('Verified project-local resource copy is missing: ' + virtual_path)
    if not os.path.isdir(temp_root):
        os.makedirs(temp_root)
    extension = os.path.splitext(virtual_path)[1].lower()
    temp_name = hashlib.sha1(
        _resource_identity(resource).encode('utf-8', 'replace')).hexdigest()[:16]
    temp_path = os.path.join(temp_root, temp_name + extension)
    shutil.copyfile(project_copy, temp_path)
    if os.path.getsize(temp_path) != os.path.getsize(project_copy):
        raise IOError('TEMP staging copy failed size verification: ' + virtual_path)
    return temp_path


def _resource_identity(resource):
    return '|'.join([
        _text(resource.get('path')),
        _text(resource.get('source_type')),
        _text(resource.get('package_path')),
        _text(resource.get('member_path'))
    ])


def _load_worker(extension):
    module_name, label = CORE_WORKERS[extension]
    module = __import__(module_name)
    return module, label


def _analysis_workspace(temp_root, analysis_root):
    """Resolve an analysis directory and reject every path outside TEMP."""
    temp_root = os.path.realpath(os.path.abspath(temp_root))
    analysis_root = os.path.realpath(os.path.abspath(analysis_root))
    if analysis_root == temp_root or not _inside(temp_root, analysis_root):
        raise ValueError('Model analysis output must be inside the dedicated TEMP workspace; wotdata is not allowed.')
    return analysis_root


def analyze_model_resources(model, resources, client_root, temp_root, analysis_root,
                             project_res_root=None):
    """Decode selected resources into the isolated Model Viewer TEMP workspace."""
    if not client_root or not os.path.isdir(client_root):
        raise ValueError('Select and verify the original Game res source folder before local analysis.')
    analysis_root = _analysis_workspace(temp_root, analysis_root)
    if not os.path.isdir(analysis_root):
        os.makedirs(analysis_root)
    model_path = _text(model.get('model_path', ''))
    model_key = hashlib.sha1(model_path.encode('utf-8', 'replace')).hexdigest()[:16]
    output_dir = os.path.join(analysis_root, model_key)
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)

    results = []
    lines = [
        'MODEL ANALYSIS: %s' % model_path,
        'Output: %s' % output_dir,
        'Selected catalog resources: %d' % len(resources),
        ''
    ]
    seen = set()
    for index, resource in enumerate(resources):
        identity = _resource_identity(resource)
        if identity in seen:
            continue
        seen.add(identity)
        virtual_path = _text(resource.get('path', ''))
        extension = os.path.splitext(virtual_path)[1].lower()
        if extension not in CORE_WORKERS:
            continue
        source_type = _text(resource.get('source_type', ''))
        if source_type == 'repl_runtime':
            results.append({'path': virtual_path, 'status': 'runtime_only',
                            'message': 'Observed by REPL; no local payload available.'})
            lines.append('[RUNTIME ONLY] %s' % virtual_path)
            continue

        temp_path = None
        output_path = os.path.join(
            output_dir, '%03d_%s.json' % (index, _safe_name(virtual_path)))
        try:
            temp_path = _source_temp(resource, client_root, temp_root, project_res_root)
            worker, worker_label = _load_worker(extension)
            response = worker.run_worker({
                'operation': 'decode',
                'input_path': temp_path,
                'output_path': output_path
            })
            if response.get('status') != 'success':
                raise RuntimeError(response.get('message') or 'Decoder returned no success status')
            if not os.path.isfile(output_path) or os.path.getsize(output_path) <= 0:
                raise RuntimeError('Decoder did not create a non-empty JSON artifact')
            with open(output_path, 'rb') as stream:
                decoded = json.loads(stream.read().decode('utf-8'))
            if not isinstance(decoded, dict):
                raise ValueError('Decoded artifact root is not a JSON object')
            record = {
                'path': virtual_path,
                'extension': extension,
                'source_type': source_type,
                'package_path': resource.get('package_path', ''),
                'member_path': resource.get('member_path', ''),
                'status': 'decoded',
                'artifact': output_path,
                'worker': worker_label,
                'details': response.get('details', {})
            }
            results.append(record)
            lines.append('[DECODED] %s' % virtual_path)
            lines.append('  worker=%s source=%s' % (worker_label, source_type))
            lines.append('  artifact=%s' % output_path)
            if extension == '.primitives_processed':
                details = response.get('details', {})
                lines.append('  sections=%s vertices=%s triangles=%s groups=%s unknown=%s' % (
                    details.get('section_count', '?'), details.get('vertices', '?'),
                    details.get('triangles', '?'), details.get('groups', '?'),
                    details.get('unknown_sections', '?')))
            # Delete the temporary source only after output is present and valid.
            remove_temp_copy(temp_root, temp_path)
            temp_path = None
        except Exception as exc:
            results.append({'path': virtual_path, 'status': 'error',
                            'source_type': source_type, 'message': _text(exc),
                            'temp_copy': temp_path or ''})
            lines.append('[ERROR] %s: %s' % (virtual_path, _text(exc)))
            if temp_path:
                lines.append('  TEMP retained for diagnosis: %s' % temp_path)

    report = {
        'schema_version': 1,
        'model_path': model_path,
        'model_id': model_key,
        'results': results,
        'notes': [
            'Only selected core resources were decoded.',
            'This report belongs to the separate Model Viewer workspace, not the general knowledge base.',
            'Unknown fields remain UNKNOWN in the underlying worker output.',
            'Same-directory candidates are not asserted to be dependencies.',
            'REPL runtime observations are not treated as local payloads.'
        ]
    }
    report_path = os.path.join(output_dir, 'analysis_report.json')
    temp_report = report_path + '.building'
    with open(temp_report, 'wb') as stream:
        stream.write(json.dumps(report, ensure_ascii=True, sort_keys=True,
                                indent=2).encode('utf-8'))
        stream.flush()
    if os.path.exists(report_path):
        os.remove(report_path)
    os.rename(temp_report, report_path)
    lines.extend(['', 'Decoded resources: %d' % sum(
        1 for item in results if item.get('status') == 'decoded'),
        'Errors: %d' % sum(1 for item in results if item.get('status') == 'error'),
        'Report: %s' % report_path])
    return {'status': 'success', 'message': 'Model analysis completed.',
            'report_path': report_path, 'results': results, 'lines': lines}


def export_model_resources(model, resources, client_root, temp_root, destination,
                            project_res_root=None):
    """Export selected catalog resources while preserving source provenance."""
    if not client_root or not os.path.isdir(client_root):
        raise ValueError('Select and verify the original Game res source folder before exporting local resources.')
    destination = os.path.realpath(os.path.abspath(destination))
    if not os.path.isdir(destination):
        os.makedirs(destination)
    model_path = _text(model.get('model_path', ''))
    model_key = hashlib.sha1(model_path.encode('utf-8', 'replace')).hexdigest()[:12]
    bundle_root = os.path.join(destination, _safe_name(model_key + '_' + os.path.basename(model_path)))
    if not os.path.isdir(bundle_root):
        os.makedirs(bundle_root)

    manifest = {
        'schema_version': 1,
        'model_path': model_path,
        'exported_resources': [],
        'skipped_resources': [],
        'notes': [
            'Same-directory candidates are exported as candidates, not confirmed dependencies.',
            'PKG membership does not prove runtime precedence.',
            'REPL-only observations are not local files and are not exported.'
        ]
    }
    lines = ['EXPORT: %s' % model_path, 'Destination: %s' % bundle_root, '']
    seen = set()
    for resource in resources:
        identity = _resource_identity(resource)
        if identity in seen:
            continue
        seen.add(identity)
        virtual_path = _text(resource.get('path', ''))
        source_type = _text(resource.get('source_type', ''))
        if source_type == 'repl_runtime':
            manifest['skipped_resources'].append({
                'path': virtual_path, 'reason': 'REPL observation has no local payload'})
            lines.append('[SKIPPED - REPL ONLY] %s' % virtual_path)
            continue
        temp_path = None
        try:
            if source_type == 'package':
                package_relative = _safe_relative(resource.get('package_path', ''))
                member_relative = _safe_relative(resource.get('member_path') or virtual_path)
                relative_output = '_packages/%s/%s' % (
                    _safe_name(package_relative), member_relative)
            else:
                relative_output = _safe_relative(virtual_path)
            target = os.path.realpath(os.path.join(bundle_root, *relative_output.split('/')))
            if not _inside(bundle_root, target) or target == bundle_root:
                raise ValueError('Export target escaped bundle directory')
            parent = os.path.dirname(target)
            if not os.path.isdir(parent):
                os.makedirs(parent)
            temp_path = _source_temp(resource, client_root, temp_root)
            shutil.copy2(temp_path, target)
            if not os.path.isfile(target) or os.path.getsize(target) != os.path.getsize(temp_path):
                raise IOError('Exported file failed size verification')
            record = {
                'path': virtual_path,
                'source_type': source_type,
                'package_path': resource.get('package_path', ''),
                'member_path': resource.get('member_path', ''),
                'relation': resource.get('relation', ''),
                'export_path': target,
                'size_bytes': os.path.getsize(target)
            }
            manifest['exported_resources'].append(record)
            lines.append('[EXPORTED] %s' % virtual_path)
            lines.append('  -> %s' % target)
            remove_temp_copy(temp_root, temp_path)
            temp_path = None
        except Exception as exc:
            manifest['skipped_resources'].append({
                'path': virtual_path, 'reason': _text(exc),
                'temp_copy_retained': temp_path or ''})
            lines.append('[ERROR] %s: %s' % (virtual_path, _text(exc)))
            if temp_path:
                lines.append('  TEMP retained: %s' % temp_path)

    manifest_path = os.path.join(bundle_root, 'export_manifest.json')
    with open(manifest_path + '.building', 'wb') as stream:
        stream.write(json.dumps(manifest, ensure_ascii=True, sort_keys=True,
                                indent=2).encode('utf-8'))
        stream.flush()
    if os.path.exists(manifest_path):
        os.remove(manifest_path)
    os.rename(manifest_path + '.building', manifest_path)
    lines.extend(['', 'Exported: %d' % len(manifest['exported_resources']),
                  'Skipped/errors: %d' % len(manifest['skipped_resources']),
                  'Manifest: %s' % manifest_path])
    return {'status': 'success', 'message': 'Model resource export finished.',
            'manifest_path': manifest_path, 'lines': lines}
