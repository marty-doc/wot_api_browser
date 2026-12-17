# -*- coding: utf-8 -*-
from __future__ import print_function

"""Read-only indexer for World of Tanks .pkg ZIP containers.

The scanner reads ZIP central-directory metadata only. It never extracts,
rewrites, or deletes files from the game installation.
"""

import json
import os
import time
import zipfile


def _safe_text(value):
    try:
        if isinstance(value, bytes):
            return value.decode('utf-8', 'replace')
        return value
    except Exception:
        return str(value)


def _inside(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _package_root(client_root):
    candidates = [
        os.path.join(client_root, 'res', 'packages'),
        os.path.join(client_root, 'packages')
    ]
    for candidate in candidates:
        if os.path.isdir(candidate):
            return candidate
    raise IOError('Could not find res\\packages or packages under the selected client folder.')


def scan_packages(client_root, output_path, progress_callback=None):
    """Build a JSON inventory of .pkg archives without extracting payloads."""
    client_root = os.path.abspath(client_root)
    if not os.path.isdir(client_root):
        raise IOError('Selected game client folder does not exist: %s' % client_root)
    if _inside(client_root, output_path):
        raise ValueError('Package inventory output must be outside the original WoT client folder.')

    package_root = _package_root(client_root)
    packages = []
    package_paths = []
    for current_root, dirs, filenames in os.walk(package_root):
        dirs[:] = [name for name in dirs if not os.path.islink(os.path.join(current_root, name))]
        for filename in filenames:
            if filename.lower().endswith('.pkg'):
                package_paths.append(os.path.join(current_root, filename))
    package_paths.sort(key=lambda value: value.lower())

    total = len(package_paths)
    for index, package_path in enumerate(package_paths):
        relative_path = os.path.relpath(package_path, client_root).replace('\\', '/')
        stat = os.stat(package_path)
        item = {
            'path': relative_path,
            'name': os.path.basename(package_path),
            'size_bytes': int(stat.st_size),
            'mtime': int(stat.st_mtime),
            'format': 'unknown',
            'entry_count': 0,
            'file_count': 0,
            'directory_count': 0,
            'uncompressed_bytes': 0,
            'entries': [],
            'error': ''
        }
        try:
            archive = zipfile.ZipFile(package_path, 'r')
            try:
                infos = archive.infolist()
                item['format'] = 'zip'
                item['entry_count'] = len(infos)
                for info in infos:
                    name = _safe_text(info.filename).replace('\\', '/')
                    is_directory = name.endswith('/')
                    if is_directory:
                        item['directory_count'] += 1
                    else:
                        item['file_count'] += 1
                    item['uncompressed_bytes'] += int(info.file_size)
                    item['entries'].append({
                        'path': name,
                        'size_bytes': int(info.file_size),
                        'compressed_bytes': int(info.compress_size),
                        'crc32': '%08x' % (info.CRC & 0xffffffff),
                        'compression': int(info.compress_type),
                        'is_directory': bool(is_directory),
                        'encrypted': bool(info.flag_bits & 1)
                    })
            finally:
                archive.close()
        except Exception as exc:
            item['format'] = 'unreadable'
            item['error'] = _safe_text(exc)[:1000]
        packages.append(item)
        if progress_callback is not None:
            progress_callback(index + 1, total, relative_path)

    payload = {
        'schema_version': 1,
        'created_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'client_root': client_root,
        'package_root': os.path.relpath(package_root, client_root).replace('\\', '/'),
        'package_count': total,
        'read_mode': 'zip central-directory metadata only; no extraction',
        'packages': packages
    }
    parent = os.path.dirname(output_path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    temp_path = output_path + '.tmp'
    stream = open(temp_path, 'wb')
    try:
        stream.write(json.dumps(payload, ensure_ascii=True, sort_keys=True,
                                indent=2).encode('utf-8'))
        stream.flush()
    finally:
        stream.close()
    backup_path = output_path + '.old'
    if os.path.exists(backup_path):
        os.remove(backup_path)
    if os.path.exists(output_path):
        os.rename(output_path, backup_path)
    try:
        os.rename(temp_path, output_path)
        if os.path.exists(backup_path):
            os.remove(backup_path)
    except Exception:
        if os.path.exists(backup_path) and not os.path.exists(output_path):
            os.rename(backup_path, output_path)
        raise
    return payload
