# -*- coding: utf-8 -*-
from __future__ import print_function

"""Copy selected resource types from a read-only WoT res map into project res/.

Python 2.7 compatible. Original game files and PKG archives are never modified.
"""

import json
import os
import shutil
import tempfile
import zipfile
import zlib


def _safe_relative(value):
    value = value.replace('\\', '/').strip('/')
    if not value or value.startswith('/') or (len(value) > 1 and value[1] == ':'):
        raise ValueError('Unsafe resource path: %s' % value)
    parts = value.split('/')
    if any(part in ('', '.', '..') for part in parts):
        raise ValueError('Unsafe resource path: %s' % value)
    return '/'.join(parts)


def _inside(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _extension(path):
    name = path.replace('\\', '/').rsplit('/', 1)[-1]
    if name.startswith('.') and len(name) > 1:
        return 'Hidden files'
    return os.path.splitext(name)[1].lower() or '[no extension]'


def _install_replacement(temp_path, target):
    """Install a verified temporary file, restoring the old file on failure."""
    backup_path = None
    if os.path.exists(target):
        descriptor, backup_path = tempfile.mkstemp(
            prefix='.resource_copy_backup_', dir=os.path.dirname(target))
        os.close(descriptor)
        os.remove(backup_path)
        os.rename(target, backup_path)
    try:
        os.rename(temp_path, target)
    except Exception:
        if backup_path and os.path.exists(backup_path):
            os.rename(backup_path, target)
        raise
    if backup_path and os.path.exists(backup_path):
        os.remove(backup_path)
    return bool(backup_path)


def copy_resource_type(res_root, map_dir, manifest_path, extension,
                       destination_root, progress_callback=None):
    """Copy one extension from loose res files and PKG members.

    PKG members are written at their internal relative paths, without a
    package-name directory. Existing project files at the same path are
    replaced after the incoming file has been verified.
    Returns counts and a bounded list of error descriptions.
    """
    res_root = os.path.realpath(os.path.abspath(res_root))
    destination_root = os.path.realpath(os.path.abspath(destination_root))
    if not os.path.isdir(res_root):
        raise IOError('Original res folder does not exist: %s' % res_root)
    if _inside(res_root, destination_root) or _inside(destination_root, res_root):
        raise ValueError('Destination res folder must be separate from the original game res folder.')

    stream = open(manifest_path, 'rb')
    try:
        manifest = json.loads(stream.read().decode('utf-8'))
    finally:
        stream.close()
    if not manifest.get('complete'):
        raise IOError('Resource map is incomplete. Run Scan res first.')
    if os.path.normcase(os.path.realpath(manifest.get('client_root', ''))) != os.path.normcase(res_root):
        raise IOError('Resource map belongs to a different res folder. Run Scan res again.')

    local_names = manifest.get('local_maps') or [manifest.get('local_map')]
    virtual_names = manifest.get('virtual_maps') or [manifest.get('virtual_map')]
    local_paths = [os.path.join(map_dir, name) for name in local_names if name]
    virtual_paths = [os.path.join(map_dir, name) for name in virtual_names if name]
    for path in local_paths + virtual_paths:
        if not os.path.isfile(path):
            raise IOError('Resource map shard is missing: %s' % path)

    wanted = extension.lower()
    counts = {'matched': 0, 'copied': 0, 'replaced': 0,
              'skipped_existing': 0, 'errors': 0, 'bytes': 0}
    errors = []
    seen = set()

    def report(path):
        if progress_callback is not None:
            progress_callback(counts, path)

    def copy_loose(relative):
        relative = _safe_relative(relative)
        key = relative.lower()
        if key in seen or _extension(relative) != wanted:
            return
        seen.add(key)
        counts['matched'] += 1
        source = os.path.realpath(os.path.join(res_root, *relative.split('/')))
        if not _inside(res_root, source) or not os.path.isfile(source):
            raise IOError('Loose resource is missing or outside res: %s' % relative)
        target = os.path.realpath(os.path.join(destination_root, *relative.split('/')))
        if not _inside(destination_root, target):
            raise ValueError('Destination path escaped project res: %s' % relative)
        parent = os.path.dirname(target)
        if not os.path.isdir(parent):
            os.makedirs(parent)
        descriptor, temp_path = tempfile.mkstemp(
            prefix='.resource_copy_', dir=parent)
        os.close(descriptor)
        try:
            shutil.copyfile(source, temp_path)
            if os.path.getsize(source) != os.path.getsize(temp_path):
                raise IOError('Copied file size verification failed: %s' % relative)
            replaced = _install_replacement(temp_path, target)
            temp_path = None
            counts['copied'] += 1
            if replaced:
                counts['replaced'] += 1
            counts['bytes'] += os.path.getsize(target)
            report(relative)
        finally:
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

    # Loose resources are processed first. The first source occurrence for a
    # logical path wins; later duplicate entries are not extracted again.
    for map_path in local_paths:
        with open(map_path, 'rb') as source:
            for raw in source:
                if not raw.strip():
                    continue
                record = json.loads(raw.decode('utf-8'))
                relative = record.get('path', '')
                if relative and _extension(relative) == wanted:
                    try:
                        copy_loose(relative)
                    except Exception as exc:
                        counts['errors'] += 1
                        if len(errors) < 100:
                            errors.append('%s: %s' % (relative, exc))

    for map_path in virtual_paths:
        with open(map_path, 'rb') as source:
            for raw in source:
                if not raw.strip():
                    continue
                record = json.loads(raw.decode('utf-8'))
                if record.get('source_type') != 'package':
                    continue
                member = record.get('member_path', '')
                if not member or _extension(member) != wanted:
                    continue
                try:
                    member = _safe_relative(member)
                    key = member.lower()
                    if key in seen:
                        continue
                    seen.add(key)
                    counts['matched'] += 1
                    package_relative = _safe_relative(record.get('package_path', ''))
                    package_path = os.path.realpath(os.path.join(
                        res_root, *package_relative.split('/')))
                    if not _inside(res_root, package_path) or not os.path.isfile(package_path):
                        raise IOError('PKG archive is missing or outside res.')
                    target = os.path.realpath(os.path.join(
                        destination_root, *member.split('/')))
                    if not _inside(destination_root, target):
                        raise ValueError('Destination path escaped project res.')
                    parent = os.path.dirname(target)
                    if not os.path.isdir(parent):
                        os.makedirs(parent)
                    descriptor, temp_path = tempfile.mkstemp(
                        prefix='.resource_copy_', dir=parent)
                    os.close(descriptor)
                    archive = zipfile.ZipFile(package_path, 'r')
                    crc = 0
                    copied = 0
                    try:
                        info = archive.getinfo(member)
                        if info.flag_bits & 1:
                            raise IOError('Encrypted PKG member is not supported.')
                        source_member = archive.open(info, 'r')
                        try:
                            output = open(temp_path, 'wb')
                            try:
                                while True:
                                    chunk = source_member.read(1024 * 1024)
                                    if not chunk:
                                        break
                                    output.write(chunk)
                                    copied += len(chunk)
                                    crc = zlib.crc32(chunk, crc)
                                output.flush()
                            finally:
                                output.close()
                        finally:
                            source_member.close()
                        if copied != int(info.file_size) or (crc & 0xffffffff) != (info.CRC & 0xffffffff):
                            raise IOError('PKG member failed size/CRC verification; temporary file retained.')
                        replaced = _install_replacement(temp_path, target)
                        temp_path = None
                    finally:
                        archive.close()
                        if temp_path and os.path.exists(temp_path):
                            os.remove(temp_path)
                    counts['copied'] += 1
                    if replaced:
                        counts['replaced'] += 1
                    counts['bytes'] += copied
                    report(member)
                except Exception as exc:
                    counts['errors'] += 1
                    if len(errors) < 100:
                        errors.append('%s: %s' % (member, exc))

    counts['errors_detail'] = errors
    return counts
