# -*- coding: utf-8 -*-
from __future__ import print_function
"""Read-only ResMgr VFS inventory mixin; Python 2.7 compatible."""
import os
import socket
import traceback
import time

MAX_REPL_VFS_DIRECTORIES = 0
REPL_PAUSE_SECONDS = 0.0
MAX_REPL_VFS_ENTRIES_PER_DIRECTORY = 0

try:
    from .research_exclusions import is_excluded_vfs_path
except Exception:
    from research_exclusions import is_excluded_vfs_path

def _text(value):
    if value is None:
        return u''
    try:
        text_type = unicode
    except NameError:
        text_type = str
    if isinstance(value, text_type):
        return value
    if isinstance(value, bytes):
        try:
            return value.decode('utf-8', 'replace')
        except Exception:
            return value.decode('latin-1', 'replace')
    try:
        return text_type(value)
    except Exception:
        return text_type(repr(value))

def to_unicode(value):
    if value is None:
        return u''
    try:
        unicode_type = unicode
    except NameError:
        unicode_type = str
    if isinstance(value, unicode_type):
        return value
    try:
        return value.decode('utf-8', 'replace')
    except Exception:
        try:
            return unicode_type(value)
        except Exception:
            return u''

def _is_excluded_vfs_path(path):
    return is_excluded_vfs_path(path)

class VFSInventoryMixin(object):
    def _build_vfs_directory_script(self, directory, inspected_paths = None):
        """List immediate VFS entries only. No leaf file is opened or read."""
        return '''
import sys, os, json
_path = %s
_result = {"directory": _path, "entries": [], "sections": [], "error": ""}
_ResMgr = sys.modules.get("ResMgr")
if _ResMgr is None:
    _result["error"] = "ResMgr is not already loaded"
else:
    try:
        _raw = _ResMgr.readDirectory(_path)
        _items = []
        if isinstance(_raw, (list, tuple)):
            for _part in _raw:
                if isinstance(_part, (list, tuple)):
                    _items.extend(list(_part))
                else:
                    _items.append(_part)
        elif _raw:
            _items = [_raw]
        if not _path and not _items:
            _root = _ResMgr.openSection("")
            if _root is not None:
                for _root_index in range(len(_root)):
                    _items.append(_root.child(_root_index).name)
        for _index, _entry in enumerate(_items):
            try:
                _name = unicode(_entry)
            except Exception:
                _name = str(_entry)
            _name = _name.strip().replace(chr(92), "/")
            if not _name:
                continue
            _clean = _name.strip("/")
            _base = _path.rstrip("/")
            if _base and (_clean == _base or _clean.startswith(_base + "/")):
                _full = _clean
            else:
                _full = (_base + "/" if _base else "") + _clean
            _parts = [part.lower() for part in _full.split("/") if part]
            if any(part == ".." for part in _parts):
                continue
            if _parts and _parts[0] in ("mods", "res_mods"):
                continue
            try:
                _is_dir = bool(_ResMgr.isDir(_full))
            except Exception:
                _is_dir = _name.endswith("/")
            try:
                _is_file = bool(_ResMgr.isFile(_full))
            except Exception:
                _is_file = not _is_dir
            _kind = "directory" if _is_dir else ("file" if _is_file else "unknown")
            _result["entries"].append({
                "name": _name, "path": _full, "kind": _kind,
                "extension": os.path.splitext(_name)[1].lower(),
                "index": int(_index)
            })
            if %d and len(_result["entries"]) >= %d:
                break
    except Exception as _exc:
        _result["error"] = str(_exc)[:2000]
print(json.dumps(_result, ensure_ascii=True))
''' % (repr(_text(directory)),
       int(MAX_REPL_VFS_ENTRIES_PER_DIRECTORY),
       int(MAX_REPL_VFS_ENTRIES_PER_DIRECTORY))

    def _run_vfs_research(self):
        """Breadth-first VFS inventory with serialized requests; no queue is persisted."""
        # User-installed client modifications are deliberately outside the
        # research scope. Never seed mods/res_mods into the VFS work queue.
        # Discover every root namespace dynamically first. Known roots remain
        # as fallback coverage if a client build does not expose root listing.
        # Begin at the VFS root. Child directories are appended only after
        # their immediate parent listing has been completely received.
        roots = ['']
        fallback_roots = (
            'scripts', 'gui', 'maps', 'vehicles', 'content', 'particles',
            'objects', 'spaces', 'text', 'audio', 'fonts', 'system',
            'shaders', 'environment', 'flora', 'res/packages')
        # Never read a previous VFS queue or completed-path list. Each run
        # starts at the VFS root and discovers its own descendants.
        completed_paths = []
        pending = list(roots)
        root_discovery_error = ''
        self.vfs_inspected_sections = set()
        completed = 0
        queued = set(pending)
        processed_this_run = 0
        failures = 0
        failed_paths = []
        pending_index = 0
        request_buffer = []

        # Index inspected files by their immediate parent once. This avoids
        # rescanning the complete section set for every VFS directory.
        inspected_by_parent = {}
        for inspected_path in self.vfs_inspected_sections:
            parent = inspected_path.rsplit('/', 1)[0] if '/' in inspected_path else ''
            inspected_by_parent.setdefault(parent, set()).add(inspected_path)

        def _flush_vfs_index():
            if self.wotdata_store is not None:
                try:
                    self.wotdata_store.flush_index()
                except Exception:
                    self.emit(u'WARNING: periodic wotdata index flush failed: %s' % to_unicode(traceback.format_exc()[-500:]))

        if self.research_progress is not None:
            for _seed_path in pending:
                _seed = _text(_seed_path).strip('/')
                _seed_depth = _seed.count('/') + 1 if _seed else 0
                self._progress_node('vfs.path:' + _seed,
                    _seed or u'VFS root', 'vfs_directory', 'vfs.directories',
                    'DISCOVERED', _seed_depth,
                    {'dispatch_scope': 'vfs',
                     'dispatch_level': _seed_depth})
        self.emit(u'REPL: starting complete ResMgr VFS inventory; one directory request per REPL round trip.')
        while (pending_index < len(pending) or request_buffer) and not self.stop_event.is_set():
            if MAX_REPL_VFS_DIRECTORIES and processed_this_run >= MAX_REPL_VFS_DIRECTORIES:
                self.emit(u'REPL: per-run VFS directory limit reached (%d); this run is incomplete; a later Full Scan starts over.' % MAX_REPL_VFS_DIRECTORIES)
                break
            if not request_buffer:
                batch_limit = 1
                if MAX_REPL_VFS_DIRECTORIES:
                    batch_limit = min(
                        batch_limit,
                        max(0, MAX_REPL_VFS_DIRECTORIES - processed_this_run))
                request_directories = pending[pending_index:pending_index + batch_limit]
                if request_directories:
                    _first = _text(request_directories[0]).strip('/')
                    _batch_depth = _first.count('/') + 1 if _first else 0
                    request_directories = [
                        path for path in request_directories
                        if ((_text(path).strip('/').count('/') + 1)
                            if _text(path).strip('/') else 0) == _batch_depth
                    ]
                    if (self.research_progress is not None and
                            not self.research_progress.can_start_layer('vfs', _batch_depth)):
                        self.emit(u'REPL: VFS layer barrier blocked depth %d; preserving the queue.' % _batch_depth)
                        break
                if not request_directories:
                    break
                commands = []
                for request_directory in request_directories:
                    request_directory = _text(request_directory).strip('/')
                    inspected = list(inspected_by_parent.get(request_directory, ()))
                    script = self._build_vfs_directory_script(request_directory, inspected)
                    commands.append('exec(%r)' % script)
                try:
                    responses = self.client.request_many(commands)
                    if not isinstance(responses, (list, tuple)) or len(responses) != len(request_directories):
                        raise ValueError('REPL returned %d VFS responses for %d directory requests.' % (len(responses) if isinstance(responses, (list, tuple)) else -1, len(request_directories)))
                except (socket.error, socket.timeout) as exc:
                    self.client_disconnected = True
                    self.emit(u'REPL transport failure during VFS batch; stopping this run: %s' % to_unicode(exc))
                    raise
                request_buffer.extend(zip(request_directories, responses))
                pending_index += len(request_directories)

            directory, response = request_buffer.pop(0)
            try:
                directory = _text(directory).strip('/')
                result = self._decode_json_response(response)
                if not isinstance(result, dict):
                    raise ValueError('Unexpected ResMgr directory response')
                entries = result.get('entries', [])
                sections = result.get('sections', [])
                error = result.get('error', '')
                root_has_directories = any(
                    isinstance(item, dict) and item.get('kind') == 'directory'
                    for item in entries)
                if not directory and not error and not root_has_directories:
                    error = ('VFS root listing returned no directories; '
                             'known namespace roots will be checked as fallback.')
                self._progress_node('vfs.path:' + directory,
                    directory or u'VFS root', 'vfs_directory',
                    ('vfs.directories' if not directory else
                     'vfs.path:' + (directory.rsplit('/', 1)[0] if '/' in directory else '')),
                    'INSPECTING', directory.count('/') + 1 if directory else 0)
                for item in entries:
                    if item.get('kind') == 'directory':
                        child = _text(item.get('path', '')).strip('/')
                        if (child and not _is_excluded_vfs_path(child)
                                and child not in queued):
                            queued.add(child)
                            pending.append(child)
                            parent_path = child.rsplit('/', 1)[0] if '/' in child else ''
                            self._progress_node('vfs.path:' + child, child,
                                'vfs_directory',
                                ('vfs.directories' if not parent_path else 'vfs.path:' + parent_path),
                                'DISCOVERED', child.count('/') + 1)
                    elif item.get('kind') == 'file':
                        resource_path = _text(item.get('path', '')).strip('/')
                        if resource_path and not _is_excluded_vfs_path(resource_path):
                            self.vfs_files.add(resource_path)

                # Defense in depth: discard excluded paths even if a REPL
                # response unexpectedly contains them.
                entries = [
                    item for item in entries
                    if not _is_excluded_vfs_path(item.get('path', ''))
                ]
                sections = [
                    section for section in sections
                    if not _is_excluded_vfs_path(section.get('path', ''))
                ]
                successful_section_paths = []
                for section in sections:
                    if not section.get('error') and section.get('path'):
                        section_path = _text(section.get('path')).strip('/')
                        self.vfs_files.add(section_path)
                        successful_section_paths.append(section_path)

                # Persist each directory's findings immediately; defer the
                # expensive global checkpoint/index rewrites to small batches.
                store_error = False
                if self.wotdata_store is not None:
                    try:
                        self.wotdata_store.save_resource_batch(
                            directory, entries, sections, error, update_index=False)
                    except Exception:
                        store_error = True
                        store_trace = traceback.format_exc()
                        self.emit(u'WARNING: wotdata resource inventory save failed for %s: %s' % (directory, to_unicode(store_trace[-700:])))
                        try:
                            self.error_reporter.save_error('WOTDATA_VFS', directory, store_trace)
                        except Exception:
                            pass
                section_errors = any(section.get('error') for section in sections if isinstance(section, dict))
                if not store_error:
                    self._progress_node('vfs.path:' + directory,
                        directory or u'VFS root', 'vfs_directory',
                        ('vfs.directories' if not directory else
                         'vfs.path:' + (directory.rsplit('/', 1)[0] if '/' in directory else '')),
                        'ERROR' if (error or section_errors) else 'INSPECTED',
                        directory.count('/') + 1 if directory else 0,
                        {'entries': len(entries), 'sections': len(sections),
                         'error': _text(error)[:500]})
                    for section_path in successful_section_paths:
                        self.vfs_inspected_sections.add(section_path)
                        parent = section_path.rsplit('/', 1)[0] if '/' in section_path else ''
                        inspected_by_parent.setdefault(parent, set()).add(section_path)

                if store_error:
                    self._progress_node('vfs.path:' + directory,
                        directory or u'VFS root', 'vfs_directory',
                        ('vfs.directories' if not directory else
                         'vfs.path:' + (directory.rsplit('/', 1)[0] if '/' in directory else '')),
                        'ERROR', directory.count('/') + 1 if directory else 0,
                        {'error': u'Knowledge store could not persist this directory.'})
                if error and not directory:
                    # Some client builds do not expose a useful root listing,
                    # either by raising an error or by returning no directories.
                    # Preserve the coverage gap, then inspect known roots.
                    root_discovery_error = _text(error)[:1000]
                    failures += 1
                    failed_paths.append(directory)
                    self.coverage_incomplete = True
                    try:
                        self.error_reporter.save_error(
                            'VFS_ROOT_DISCOVERY', 'ResMgr.readDirectory("")',
                            root_discovery_error)
                    except Exception:
                        pass
                    self.emit(u'REPL: VFS root listing unavailable; continuing with known roots: %s' % to_unicode(root_discovery_error[:300]))
                    for fallback_root in fallback_roots:
                        if (fallback_root not in queued and
                                not _is_excluded_vfs_path(fallback_root)):
                            queued.add(fallback_root)
                            pending.append(fallback_root)
                elif error or section_errors or store_error:
                    failures += 1
                    failed_paths.append(directory)
                else:
                    completed_paths.append(directory)
                completed += 1
                processed_this_run += 1
            except Exception:
                failures += 1
                error_text = to_unicode(traceback.format_exc())[-1500:]
                if self.wotdata_store is not None:
                    try:
                        self.wotdata_store.save_resource_batch(
                            directory, [], [], error_text, update_index=False)
                    except Exception:
                        self.emit(u'WARNING: could not persist VFS error for %s: %s' % (directory, to_unicode(traceback.format_exc()[-500:])))
                completed += 1
                processed_this_run += 1
                failed_paths.append(directory)
                self._progress_node('vfs.path:' + directory,
                    directory or u'VFS root', 'vfs_directory',
                    ('vfs.directories' if not directory else
                     'vfs.path:' + (directory.rsplit('/', 1)[0] if '/' in directory else '')),
                    'ERROR', directory.count('/') + 1 if directory else 0,
                    {'error': error_text[-500:]})
                self.emit(u'REPL: VFS directory failed: %s — %s' % (directory, error_text[-300:]))

            if processed_this_run and processed_this_run % 10 == 0:
                _flush_vfs_index()

            if completed % 100 == 0:
                remaining = len(request_buffer) + max(0, len(pending) - pending_index)
                self.emit_status(u'REPL: ResMgr VFS inventory', u'This run: %d; cumulative processed: %d; queued: %d; errors: %d' % (processed_this_run, completed, remaining, failures), processed_this_run, MAX_REPL_VFS_DIRECTORIES, current_file=directory, elapsed=0.0, workers=1, slow_count=failures)
            if REPL_PAUSE_SECONDS > 0:
                time.sleep(REPL_PAUSE_SECONDS)

        if self.wotdata_store is not None:
            try:
                self.wotdata_store.flush_index()
            except Exception:
                self.emit(u'WARNING: final wotdata index flush failed: %s' % to_unicode(traceback.format_exc()[-700:]))

        pending_count = len(request_buffer) + max(0, len(pending) - pending_index)
        if failed_paths or pending_count:
            self.errors += max(1, failures)
            self.coverage_incomplete = True
        final_status = ('partial' if self.stop_event.is_set() else
                        'partial' if failed_paths or pending_count else 'complete')
        self.emit(u'REPL: VFS inventory ended. Directories processed: %d; not reached: %d; errors: %d.%s' % (
            completed, pending_count + len(failed_paths), failures,
            u' Root listing unavailable; known-root fallback was used.'
            if root_discovery_error else u''))
        return final_status
