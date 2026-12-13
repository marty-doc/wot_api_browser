# -*- coding: utf-8 -*-
from __future__ import print_function

"""Build local and virtual resource maps without extracting whole PKG archives.

Python 2.7 compatible. Game-client paths are read-only. Individual resources
are copied to TEMP only when a later research task explicitly requests them.
"""

import hashlib
import json
import os
import re
import shutil
import time
import zipfile
import zlib

from research_exclusions import is_excluded_vfs_path


def _text(value):
    try:
        if isinstance(value, bytes):
            return value.decode('utf-8', 'replace')
        return value
    except Exception:
        return str(value)


def _safe_relative(value):
    value = _text(value).replace(chr(92), '/').strip('/')
    if not value or value.startswith('/') or re.match(r'^[A-Za-z]:', value):
        raise ValueError('Unsafe relative path: %s' % value)
    parts = value.split('/')
    if any(part in ('', '.', '..') for part in parts):
        raise ValueError('Unsafe relative path: %s' % value)
    return '/'.join(parts)

def _inside(root, path):
    root = os.path.normcase(os.path.realpath(root))
    path = os.path.normcase(os.path.realpath(path))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        # Python 2.7 has no commonpath.
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _atomic_json(path, payload):
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    temp_path = path + '.building'
    stream = open(temp_path, 'wb')
    try:
        stream.write(json.dumps(payload, ensure_ascii=True, sort_keys=True,
                                indent=2).encode('utf-8'))
        stream.flush()
    finally:
        stream.close()
    backup_path = path + '.previous'
    if os.path.exists(backup_path):
        os.remove(backup_path)
    if os.path.exists(path):
        os.rename(path, backup_path)
    try:
        os.rename(temp_path, path)
        if os.path.exists(backup_path):
            os.remove(backup_path)
    except Exception:
        if os.path.exists(backup_path) and not os.path.exists(path):
            os.rename(backup_path, path)
        raise


def _atomic_resource_tree_json(path, root, local_count,
                                  package_count, logical_count):
    """Write a large logical tree incrementally to avoid JSON-sized RAM copies."""
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    temp_path = path + '.building'
    stream = open(temp_path, 'wb')
    encoder = json.JSONEncoder(ensure_ascii=True, sort_keys=True,
                               separators=(',', ':'))

    def write_node(node):
        if node['kind'] == 'file':
            stream.write('{"kind":"file","name":')
            stream.write(encoder.encode(node['name']))
            stream.write('}')
            return
        children = list(node.get('children', {}).values())
        children.sort(key=lambda item: (
            0 if item['kind'] == 'directory' else 1,
            item['name'].lower(), item['name']))
        stream.write('{"children":[')
        for index, child in enumerate(children):
            if index:
                stream.write(',')
            write_node(child)
        stream.write('],"kind":"directory","name":')
        stream.write(encoder.encode(node['name']))
        stream.write('}')

    try:
        stream.write('{"logical_file_count":%d,"local_file_occurrences":%d,' %
                     (logical_count, local_count))
        stream.write('"package_member_occurrences":%d,"root":' % package_count)
        write_node(root)
        stream.write(',"schema_version":1}')
        stream.flush()
    except Exception:
        stream.close()
        try:
            os.remove(temp_path)
        except Exception:
            pass
        raise
    else:
        stream.close()

    backup_path = path + '.previous'
    if os.path.exists(backup_path):
        os.remove(backup_path)
    if os.path.exists(path):
        os.rename(path, backup_path)
    try:
        os.rename(temp_path, path)
        if os.path.exists(backup_path):
            os.remove(backup_path)
    except Exception:
        if os.path.exists(backup_path) and not os.path.exists(path):
            os.rename(backup_path, path)
        raise


MAX_JSONL_SHARD_BYTES = 80 * 1024 * 1024


class JsonlShardWriter(object):
    """Append compact JSONL records while rotating before the shard size limit."""

    def __init__(self, output_dir, names, building_names, resume=False):
        self.output_dir = output_dir
        self.names = list(names or [])
        self.building_names = list(building_names or [])
        self.stream = None
        if not self.names:
            raise ValueError('At least one JSONL shard name is required')
        self._open_last('ab' if resume else 'wb')

    def _open_last(self, mode):
        path = os.path.join(self.output_dir, self.building_names[-1])
        self.stream = open(path, mode)

    def write(self, record):
        payload = json.dumps(
            record, ensure_ascii=True, sort_keys=True,
            separators=(',', ':')).encode('utf-8') + b'\n'
        current_path = os.path.join(
            self.output_dir, self.building_names[-1])
        current_size = os.path.getsize(current_path) if os.path.isfile(
            current_path) else 0
        if current_size and current_size + len(payload) > MAX_JSONL_SHARD_BYTES:
            self.stream.close()
            number = len(self.names) + 1
            base = os.path.splitext(self.names[0])[0]
            extension = os.path.splitext(self.names[0])[1]
            name = '%s_%03d%s' % (base.rsplit('_', 1)[0], number, extension)
            building = name + '.building'
            self.names.append(name)
            self.building_names.append(building)
            self._open_last('wb')
        self.stream.write(payload)

    def close(self):
        if self.stream is not None:
            self.stream.flush()
            self.stream.close()
            self.stream = None

    def publish(self):
        self.close()
        for building, name in zip(self.building_names, self.names):
            source = os.path.join(self.output_dir, building)
            target = os.path.join(self.output_dir, name)
            if os.path.isfile(source):
                if os.path.exists(target):
                    os.remove(target)
                os.rename(source, target)
        return list(self.names)


def _map_paths(value):
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value] if value else []


def _write_jsonl(stream, record):
    stream.write(json.dumps(record, ensure_ascii=True, sort_keys=True).encode('utf-8'))
    stream.write(b'\x0a')


def _package_files(client_root):
    """Find every .pkg archive under the client's res tree."""
    client_root = os.path.realpath(os.path.abspath(client_root))
    res_candidate = os.path.join(client_root, 'res')
    if (os.path.basename(os.path.normpath(client_root)).lower() != 'res'
            and os.path.isdir(res_candidate)):
        scan_root = res_candidate
    else:
        scan_root = client_root
    found = []
    for current_root, dirs, filenames in os.walk(scan_root):
        dirs[:] = [name for name in dirs
                   if not os.path.islink(os.path.join(current_root, name))]
        for name in sorted(filenames, key=lambda value: value.lower()):
            if not name.lower().endswith('.pkg'):
                continue
            path = os.path.join(current_root, name)
            if os.path.islink(path):
                continue
            relative = os.path.relpath(path, client_root).replace(chr(92), '/')
            found.append((path, relative))
    found.sort(key=lambda item: item[1].lower())
    return found

def _local_files(client_root):
    """Enumerate res only when given a game root; never walk client-root mods."""
    client_root = os.path.realpath(os.path.abspath(client_root))
    res_candidate = os.path.join(client_root, 'res')
    is_game_root = (os.path.basename(os.path.normpath(client_root)).lower() != 'res'
                    and os.path.isdir(res_candidate))
    scan_root = res_candidate if is_game_root else client_root
    for current_root, dirs, filenames in os.walk(scan_root):
        dirs[:] = [name for name in dirs
                   if not os.path.islink(os.path.join(current_root, name))]
        for name in sorted(filenames, key=lambda value: value.lower()):
            path = os.path.join(current_root, name)
            if os.path.islink(path) or name.lower().endswith('.wotmod'):
                continue
            relative = os.path.relpath(path, client_root).replace(chr(92), '/')
            if is_game_root and is_excluded_vfs_path(relative):
                continue
            yield path

def _load_partial_map_keys(local_paths, virtual_paths):
    local_seen = set()
    virtual_seen = set()
    for local_path in _map_paths(local_paths):
        if os.path.isfile(local_path):
            with open(local_path, 'rb') as stream:
                for raw in stream:
                    try:
                        row = json.loads(raw.decode('utf-8'))
                        if row.get('path'):
                            local_seen.add(_text(row.get('path')))
                    except Exception:
                        continue
    for virtual_path in _map_paths(virtual_paths):
        if os.path.isfile(virtual_path):
            with open(virtual_path, 'rb') as stream:
                for raw in stream:
                    try:
                        row = json.loads(raw.decode('utf-8'))
                        if row.get('source_type') == 'package':
                            key = 'package|' + _text(row.get('package_path')) + '|' + _text(row.get('member_path') or row.get('virtual_path'))
                        else:
                            key = 'loose|' + _text(row.get('source_path') or row.get('virtual_path'))
                        if key.strip('|'):
                            virtual_seen.add(key)
                    except Exception:
                        continue
    return local_seen, virtual_seen


def scan_client(client_root, output_dir, progress_callback=None, stop_event=None, resume=True):
    """Write versioned local-resource and virtual-candidate JSONL maps.

    PKG files are opened read-only for their central directories. No archive
    payload is extracted and no file under client_root is ever written.
    """
    client_root = os.path.realpath(os.path.abspath(client_root))
    if not os.path.isdir(client_root):
        raise IOError('Selected game client folder does not exist: %s' % client_root)
    if _inside(client_root, output_dir):
        raise ValueError('Map output directory must not be inside the game client.')

    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    incomplete_marker = os.path.join(output_dir, 'client_map_incomplete.json')
    resume_state = {}
    if resume and os.path.isfile(incomplete_marker):
        try:
            with open(incomplete_marker, 'rb') as marker_stream:
                resume_state = json.loads(marker_stream.read().decode('utf-8'))
        except Exception:
            resume_state = {}
    local_map_names = _map_paths(resume_state.get('local_map_names'))
    virtual_map_names = _map_paths(resume_state.get('virtual_map_names'))
    local_building_names = _map_paths(resume_state.get('local_building_names'))
    virtual_building_names = _map_paths(resume_state.get('virtual_building_names'))
    if not local_map_names and resume_state.get('local_map_name'):
        local_map_names = [resume_state.get('local_map_name')]
    if not virtual_map_names and resume_state.get('virtual_map_name'):
        virtual_map_names = [resume_state.get('virtual_map_name')]
    if not local_building_names and resume_state.get('local_building'):
        local_building_names = [resume_state.get('local_building')]
    if not virtual_building_names and resume_state.get('virtual_building'):
        virtual_building_names = [resume_state.get('virtual_building')]
    safe_resume_names = bool(
        local_map_names and virtual_map_names and
        local_building_names and virtual_building_names and
        all(os.path.basename(name) == name for name in
            local_map_names + virtual_map_names +
            local_building_names + virtual_building_names) and
        all(os.path.isfile(os.path.join(output_dir, name))
            for name in local_building_names + virtual_building_names))
    can_resume = bool(resume_state.get('client_root') == client_root and
                      safe_resume_names)
    if not can_resume:
        generation = '%s_%s' % (time.strftime('%Y%m%d_%H%M%S', time.gmtime()), int(time.time() * 1000000))
        local_name = 'local_resources_%s_001.jsonl' % generation
        virtual_name = 'virtual_resources_%s_001.jsonl' % generation
        local_map_names = [local_name]
        virtual_map_names = [virtual_name]
        local_building_names = [local_name + '.building']
        virtual_building_names = [virtual_name + '.building']
    local_name = local_map_names[0]
    virtual_name = virtual_map_names[0]
    local_seen, virtual_seen = _load_partial_map_keys(
        [os.path.join(output_dir, name) for name in local_building_names],
        [os.path.join(output_dir, name) for name in virtual_building_names]
    ) if can_resume else (set(), set())
    local_count = len(local_seen)
    virtual_count = len(virtual_seen)
    package_count = 0
    package_errors = 0
    stopped = False
    _atomic_json(incomplete_marker, {
        'status': 'building', 'client_root': client_root,
        'local_map_name': local_name, 'virtual_map_name': virtual_name,
        'local_map_names': local_map_names,
        'virtual_map_names': virtual_map_names,
        'local_building_names': local_building_names,
        'virtual_building_names': virtual_building_names,
        'local_building': local_building_names[-1],
        'virtual_building': virtual_building_names[-1],
        'partial_local_count': local_count, 'partial_virtual_count': virtual_count,
        'started_utc': resume_state.get('started_utc') or time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'resumed': bool(can_resume)
    })
    package_paths = _package_files(client_root)
    package_set = set(os.path.normcase(os.path.realpath(p)) for p in package_paths)

    try:
        local_writer = JsonlShardWriter(
            output_dir, local_map_names, local_building_names, can_resume)
        virtual_writer = JsonlShardWriter(
            output_dir, virtual_map_names, virtual_building_names, can_resume)
        try:
            for source_path in _local_files(client_root):
                if stop_event is not None and stop_event.is_set():
                    stopped = True
                    break
                try:
                    stat = os.stat(source_path)
                    relative = os.path.relpath(source_path, client_root).replace(chr(92), '/')
                    if relative in local_seen:
                        continue
                    record = {
                        'path': relative, 'size_bytes': int(stat.st_size),
                        'mtime': int(stat.st_mtime),
                        'source_type': 'local'
                    }
                    local_writer.write(record)
                    local_seen.add(relative)
                    local_count = len(local_seen)
                    # Keep extensionless dotfiles in the local catalog, but do
                    # not treat editor/tool control files as VFS resources.
                    if (os.path.basename(relative).startswith('.') and
                            not os.path.splitext(relative)[1]):
                        continue
                    if os.path.normcase(os.path.realpath(source_path)) not in package_set:
                        virtual_key = 'loose|' + relative
                        if virtual_key not in virtual_seen:
                            virtual_writer.write({
                                'source_type': 'loose',
                                'source_path': relative, 'size_bytes': int(stat.st_size),
                                'mtime': int(stat.st_mtime)
                            })
                            virtual_seen.add(virtual_key)
                            virtual_count = len(virtual_seen)
                except Exception:
                    # One inaccessible loose file must not abort the whole map.
                    continue

            total = len(package_paths)
            for index, package_path in enumerate(package_paths):
                if stop_event is not None and stop_event.is_set():
                    stopped = True
                    break
                relative_package = os.path.relpath(package_path, client_root).replace(chr(92), '/')
                item_error = ''
                try:
                    archive = zipfile.ZipFile(package_path, 'r')
                    try:
                        # infolist() reads only ZIP central-directory metadata.
                        for info in archive.infolist():
                            if stop_event is not None and stop_event.is_set():
                                stopped = True
                                break
                            if info.filename.endswith('/'):
                                continue
                            try:
                                member = _safe_relative(info.filename)
                            except ValueError:
                                continue
                            if is_excluded_vfs_path(member):
                                continue
                            virtual_key = 'package|' + relative_package + '|' + member
                            if virtual_key in virtual_seen:
                                continue
                            virtual_writer.write({
                                'source_type': 'package',
                                'package_path': relative_package,
                                'member_path': member,
                                'size_bytes': int(info.file_size),
                                'compressed_bytes': int(info.compress_size),
                                'crc32': '%08x' % (info.CRC & 0xffffffff),
                                'compression': int(info.compress_type),
                                'encrypted': bool(info.flag_bits & 1)
                            })
                            virtual_seen.add(virtual_key)
                            virtual_count = len(virtual_seen)
                    finally:
                        archive.close()
                except Exception as exc:
                    package_errors += 1
                    item_error = _text(exc)[:500]
                package_count += 1
                if progress_callback is not None:
                    progress_callback(index + 1, total, relative_package, item_error)
        finally:
            local_map_names = local_writer.names
            virtual_map_names = virtual_writer.names
            local_building_names = local_writer.building_names
            virtual_building_names = virtual_writer.building_names
            local_writer.close()
            virtual_writer.close()

        # A paused generation stays as .building JSONL files and can be
        # appended to by the next Scan. Only a complete generation is published.
        if not stopped:
            local_map_names = local_writer.publish()
            virtual_map_names = virtual_writer.publish()
        manifest = {
            'schema_version': 1,
            'created_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
            'client_root': client_root,
            'local_map': local_map_names[0],
            'virtual_map': virtual_map_names[0],
            'local_maps': local_map_names,
            'virtual_maps': virtual_map_names,
            'jsonl_shard_limit_bytes': MAX_JSONL_SHARD_BYTES,
            'local_map_sizes': [os.path.getsize(os.path.join(output_dir, name)) for name in local_map_names] if not stopped else [],
            'virtual_map_sizes': [os.path.getsize(os.path.join(output_dir, name)) for name in virtual_map_names] if not stopped else [],
            'local_file_count': local_count,
            'virtual_candidate_count': virtual_count,
            'package_count': package_count,
            'package_errors': package_errors,
            'complete': not stopped,
            'status': 'complete' if not stopped else 'paused',
            'virtual_map_note': (
                'Candidate paths from loose files and PKG entries. This is not '
                'a claim about the game engine winning/override precedence; '
                'the live ResMgr inventory remains the runtime VFS evidence.'
            )
        }
        if stopped:
            _atomic_json(incomplete_marker, {
                'status': 'paused', 'client_root': client_root,
                'local_map_name': local_name, 'virtual_map_name': virtual_name,
                'local_map_names': local_map_names,
                'virtual_map_names': virtual_map_names,
                'local_building_names': local_building_names,
                'virtual_building_names': virtual_building_names,
                'local_building': local_building_names[-1],
                'virtual_building': virtual_building_names[-1],
                'updated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                'partial_local_count': local_count,
                'partial_virtual_count': virtual_count
            })
        else:
            _atomic_json(os.path.join(output_dir, 'client_map_manifest.json'), manifest)
            if os.path.isfile(incomplete_marker):
                os.remove(incomplete_marker)
        return manifest
    except Exception:
        # Keep .building files for diagnosis; never touch client_root.
        raise


def build_resource_tree(local_map_path, virtual_map_path, output_path, res_root=None):
    """Merge loose res files and PKG members into one logical directory tree.

    Folder names are merged by relative path (case-insensitive, as on Windows).
    Package source details remain in the source maps; the display tree stores paths only.
    """
    root = {'name': 'res', 'kind': 'directory', 'children': {}}

    def add_file(relative_path):
        relative = _safe_relative(relative_path)
        parts = relative.split('/')
        # PKG containers are implementation details: their members are merged
        # into the logical res tree, so do not show res/packages itself.
        if parts[0].lower() == 'packages':
            return
        node = root
        for part in parts[:-1]:
            key = part.lower()
            child = node['children'].get(key)
            if child is None:
                child = {'name': part, 'kind': 'directory',
                         'children': {}}
                node['children'][key] = child
            node = child
            if node['kind'] != 'directory':
                raise ValueError('Resource path collides with a file: %s' % relative)
        filename = parts[-1]
        key = filename.lower()
        child = node['children'].get(key)
        if child is None:
            child = {'name': filename, 'kind': 'file'}
            node['children'][key] = child
        elif child['kind'] != 'file':
            raise ValueError('Resource file collides with a directory: %s' % relative)

    if res_root and os.path.isdir(res_root):
        res_root = os.path.realpath(os.path.abspath(res_root))
        for current_root, dirs, _files in os.walk(res_root):
            dirs[:] = [name for name in dirs
                       if not os.path.islink(os.path.join(current_root, name))
                       and not (current_root == res_root and
                                name.lower() == 'packages')]
            for dirname in dirs:
                directory_path = os.path.join(current_root, dirname)
                relative_dir = os.path.relpath(
                    directory_path, res_root).replace(os.sep, '/')
                node = root
                for part in relative_dir.split('/'):
                    key = part.lower()
                    child = node['children'].get(key)
                    if child is None:
                        child = {'name': part, 'kind': 'directory',
                                 'children': {}}
                        node['children'][key] = child
                    elif child['kind'] != 'directory':
                        raise ValueError(
                            'Resource directory collides with a file: %s' %
                            relative_dir)
                    node = child

    local_count = 0
    package_count = 0
    for map_paths, source_kind in ((_map_paths(local_map_path), 'local'),
                                   (_map_paths(virtual_map_path), 'package')):
        if not map_paths:
            raise IOError('Required client resource map is missing.')
        for map_path in map_paths:
            if not os.path.isfile(map_path):
                raise IOError('Required client resource map is missing: %s' % map_path)
            stream = open(map_path, 'rb')
            try:
                for raw_line in stream:
                    if not raw_line.strip():
                        continue
                    record = json.loads(raw_line.decode('utf-8'))
                    if source_kind == 'local':
                        relative = record.get('path', '')
                        if not relative:
                            continue
                        add_file(relative)
                        local_count += 1
                    elif record.get('source_type') == 'package':
                        relative = record.get('member_path') or record.get('virtual_path', '')
                        if not relative:
                            continue
                        add_file(relative)
                        package_count += 1
            finally:
                stream.close()

    logical_count = _count_tree_files(root)
    _atomic_resource_tree_json(
        output_path, root, local_count, package_count, logical_count)
    return {
        'schema_version': 1,
        'local_file_occurrences': local_count,
        'package_member_occurrences': package_count,
        'logical_file_count': logical_count
    }


def _count_tree_files(node):
    if node.get('kind') == 'file':
        return 1
    return sum(_count_tree_files(child)
               for child in node.get('children', {}).values())


def _file_extension(path):
    name = _text(path).replace(chr(92), '/').rsplit('/', 1)[-1]
    # Keep all dot-prefixed files together as one selectable category,
    # including names such as .gitignore and .config.json.
    if name.startswith('.') and len(name) > 1:
        return 'Hidden files'
    extension = os.path.splitext(name)[1].lower()
    return extension if extension else '[no extension]'


def build_file_type_catalog(local_map_path, virtual_map_path, output_dir):
    """Count on-disk files and PKG members by normalized extension."""
    counts = {}
    local_total = 0
    package_total = 0

    def add(path, source):
        extension = _file_extension(path)
        # PKG archives are containers, not resource file types shown in the
        # File types panel. Their members are counted by their own extensions.
        if extension == '.pkg':
            return
        row = counts.setdefault(extension, {'extension': extension, 'local_count': 0, 'package_count': 0, 'total_count': 0})
        row[source] += 1
        row['total_count'] += 1

    for map_paths, source in ((_map_paths(local_map_path), 'local_count'),
                              (_map_paths(virtual_map_path), 'package_count')):
        if not map_paths:
            raise IOError('Required client resource map is missing.')
        for map_path in map_paths:
            if not os.path.isfile(map_path):
                raise IOError('Required client resource map is missing: %s' % map_path)
            stream = open(map_path, 'rb')
            try:
                for raw_line in stream:
                    if not raw_line.strip():
                        continue
                    record = json.loads(raw_line.decode('utf-8'))
                    if source == 'local_count':
                        add(record.get('path', ''), source)
                        local_total += 1
                    elif record.get('source_type') == 'package':
                        add(record.get('member_path') or record.get('virtual_path', ''), source)
                        package_total += 1
            finally:
                stream.close()

    rows = sorted(counts.values(), key=lambda item: (-item['total_count'], item['extension']))
    try:
        from dictionary_worker import ClientDictionaries
        dictionaries = ClientDictionaries(os.path.dirname(output_dir))
        for row in rows:
            dictionaries.observe_file(row.get('extension'),
                source='local_and_package_file_catalog',
                occurrences=row.get('total_count', 1))
    except Exception:
        # The catalog remains usable if optional dictionary maintenance fails.
        pass
    note = ('Local count includes loose files and .pkg archive containers. Package count includes each file entry in each PKG archive; duplicate paths in different archives are counted separately. Loose files are not counted again from the virtual map.')
    payload = {'schema_version': 1, 'generated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), 'local_file_count': local_total, 'package_member_count': package_total, 'total_file_occurrences': local_total + package_total, 'extension_count': len(rows), 'extensions': rows, 'counting_note': note}
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    _atomic_json(os.path.join(output_dir, 'catalog.json'), payload)
    lines = ['# WoT Client File Extensions', '', '- On-disk files (loose files and PKG containers): %d' % local_total, '- Files inside PKG archives: %d' % package_total, '- Total file occurrences: %d' % (local_total + package_total), '- Distinct extensions/buckets: %d' % len(rows), '', '| Extension | Local files | PKG members | Total |', '|---|---:|---:|---:|']
    for row in rows:
        lines.append('| `%s` | %d | %d | %d |' % (row['extension'], row['local_count'], row['package_count'], row['total_count']))
    lines.extend(['', note, ''])
    markdown_path = os.path.join(output_dir, 'catalog.md')
    building_path = markdown_path + '.building'
    stream = open(building_path, 'wb')
    try:
        stream.write('\n'.join(lines).encode('utf-8'))
        stream.flush()
    finally:
        stream.close()
    backup_path = markdown_path + '.previous'
    if os.path.exists(backup_path):
        os.remove(backup_path)
    if os.path.exists(markdown_path):
        os.rename(markdown_path, backup_path)
    try:
        os.rename(building_path, markdown_path)
        if os.path.exists(backup_path):
            os.remove(backup_path)
    except Exception:
        if os.path.exists(backup_path) and not os.path.exists(markdown_path):
            os.rename(backup_path, markdown_path)
        raise
    return payload

def copy_local_resource(client_root, relative_path, temp_root):
    """Copy one loose client file into TEMP. Caller owns post-validation cleanup."""
    client_root = os.path.realpath(os.path.abspath(client_root))
    relative = _safe_relative(relative_path)
    source = os.path.realpath(os.path.join(client_root, *relative.split('/')))
    if not _inside(client_root, source) or not os.path.isfile(source):
        raise IOError('Local resource is missing or outside the client root.')
    temp_root = os.path.realpath(os.path.abspath(temp_root))
    target = os.path.realpath(os.path.join(temp_root, 'local', *relative.split('/')))
    if not _inside(temp_root, target):
        raise ValueError('Temporary target escaped TEMP.')
    parent = os.path.dirname(target)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    if os.path.exists(target):
        raise IOError('TEMP copy already exists; refusing to overwrite it: %s' % target)
    shutil.copy2(source, target)
    return target


def copy_package_resource(client_root, package_relative_path, member_path, temp_root):
    """Extract exactly one PKG member to TEMP and verify its size and CRC."""
    client_root = os.path.realpath(os.path.abspath(client_root))
    package_relative = _safe_relative(package_relative_path)
    member = _safe_relative(member_path)
    package_path = os.path.realpath(os.path.join(client_root, *package_relative.split('/')))
    if not _inside(client_root, package_path) or not os.path.isfile(package_path):
        raise IOError('Package is missing or outside the client root.')
    temp_root = os.path.realpath(os.path.abspath(temp_root))
    safe_package_name = re.sub(r'[^A-Za-z0-9_.-]', '_', os.path.basename(package_path))
    package_key = hashlib.sha1(package_relative.encode('utf-8')).hexdigest()[:12]
    target = os.path.realpath(os.path.join(temp_root, 'package', package_key + '_' + safe_package_name,
                                           *member.split('/')))
    if not _inside(temp_root, target):
        raise ValueError('Temporary target escaped TEMP.')
    parent = os.path.dirname(target)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    if os.path.exists(target):
        raise IOError('TEMP copy already exists; refusing to overwrite it: %s' % target)

    archive = zipfile.ZipFile(package_path, 'r')
    crc = 0
    copied = 0
    try:
        info = archive.getinfo(member)
        if info.flag_bits & 1:
            raise IOError('Encrypted PKG member is not supported.')
        source = archive.open(info, 'r')
        try:
            output = open(target, 'wb')
            try:
                while True:
                    chunk = source.read(1024 * 1024)
                    if not chunk:
                        break
                    output.write(chunk)
                    copied += len(chunk)
                    crc = zlib.crc32(chunk, crc)
                output.flush()
            finally:
                output.close()
        finally:
            source.close()
        if copied != int(info.file_size) or (crc & 0xffffffff) != (info.CRC & 0xffffffff):
            raise IOError('Extracted member failed size/CRC verification; TEMP copy retained.')
    finally:
        archive.close()
    return target


def remove_temp_copy(temp_root, path):
    """Delete only a file whose resolved path is strictly inside TEMP."""
    temp_root = os.path.realpath(os.path.abspath(temp_root))
    target = os.path.realpath(os.path.abspath(path))
    if not _inside(temp_root, target) or target == temp_root:
        raise ValueError('Refusing to delete a path outside TEMP.')
    if os.path.isfile(target):
        os.remove(target)
    return True
