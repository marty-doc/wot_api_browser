# -*- coding: utf-8 -*-
from __future__ import print_function
"""Background research workers. Python 2.7 compatible; no Tkinter dependencies."""
import os
import sys
import json
import time
import socket
import threading
import traceback
import datetime
import tempfile
import hashlib

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WOTDATA_DIR = os.path.join(BASE_DIR, 'wotdata')
TEMP_DIR = os.path.join(BASE_DIR, 'temp')
REPL_PAUSE_SECONDS = 0.0
MAX_REPL_MODULES = 0
MAX_REPL_BATCH = 1
MAX_REPL_OBJECTS_PER_MODULE = 0
MAX_REPL_VFS_DIRECTORIES = 0
MAX_REPL_VFS_ENTRIES_PER_DIRECTORY = 0
MAX_REPL_VFS_SECTIONS_PER_DIRECTORY = 0
MAX_REPL_VFS_SECTION_NODES = 0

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
        try:
            return text_type(repr(value))
        except Exception:
            return u''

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

def _json_bytes(value):
    return _text(json.dumps(value, ensure_ascii=False, sort_keys=True)).encode('utf-8', 'replace')

def _atomic_write(path, data):
    parent = os.path.dirname(path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    fd, temp_path = tempfile.mkstemp(prefix='.tmp_', dir=parent)
    try:
        stream = os.fdopen(fd, 'wb')
        try:
            stream.write(data)
            stream.flush()
            try:
                os.fsync(stream.fileno())
            except Exception:
                pass
        finally:
            stream.close()
        if os.path.exists(path):
            os.remove(path)
        os.rename(temp_path, path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

try:
    from .wotdata_store import WotDataStore
except Exception:
    try:
        from wotdata_store import WotDataStore
    except Exception:
        WotDataStore = None

try:
    from .static_script_worker import scan_static_scripts
    STATIC_SCRIPT_IMPORT_ERROR = ''
except Exception:
    try:
        from static_script_worker import scan_static_scripts
        STATIC_SCRIPT_IMPORT_ERROR = ''
    except Exception:
        scan_static_scripts = None
        STATIC_SCRIPT_IMPORT_ERROR = traceback.format_exc()

try:
    from .research_guidance import write_research_guidance
except Exception:
    try:
        from research_guidance import write_research_guidance
    except Exception:
        write_research_guidance = None

class StaticScriptScanner(threading.Thread):
    """Ordered Python source phase: analyze project-local res/scripts after runtime/VFS discovery."""

    def __init__(self, res_root, stop_event, ui_queue, full_scan=False, research_progress=None, dispatcher=None):
        threading.Thread.__init__(self)
        self.daemon = True
        self.res_root = _text(res_root)
        self.stop_event = stop_event
        self.ui_queue = ui_queue
        self.full_scan = bool(full_scan)
        self.research_progress = research_progress
        self.dispatcher = dispatcher
        self.manifest = None
        self.error = ''

    def emit(self, message):
        self.ui_queue.put(('log', message))

    def run(self):
        started = time.time()
        if not self.res_root or not os.path.isdir(self.res_root):
            self.error = 'Project res directory is missing: ' + self.res_root
            self.emit(u'STATIC: failed — %s' % to_unicode(self.error))
            return
        if scan_static_scripts is None:
            self.error = STATIC_SCRIPT_IMPORT_ERROR or 'Static script worker is unavailable.'
            self.emit(u'STATIC: unavailable: %s' % to_unicode(self.error[-700:]))
            return
        mode = 'Full Scan'
        self.emit(u'STATIC: %s started; source=%s' % (mode, to_unicode(self.res_root)))
        def _static_node(status, relative, source_type, package_path,
                         index, total, details):
            if self.research_progress is None or not relative:
                return
            relative = _text(relative).replace('\\', '/')
            parts = [part for part in relative.split('/') if part and part != '.']
            parent_key = 'static.sources'
            accumulated = []
            for part in parts[:-1]:
                accumulated.append(part)
                folder_path = '/'.join(accumulated)
                folder_id = 'static.dir:' + folder_path
                self.research_progress.update(folder_id, part,
                    'static_directory', parent_key, 'DISCOVERED',
                    len(accumulated), {'path': folder_path})
                parent_key = folder_id
            _scope_path = relative.lower().lstrip('/')
            if _scope_path.startswith('res/'):
                _scope_path = _scope_path[4:]
            _dispatch_scope = ('static_scripts' if
                _scope_path.startswith('scripts/') else 'static_res')
            self.research_progress.update('static.source:' + relative,
                parts[-1] if parts else relative, 'static_source',
                parent_key, status, len(parts),
                dict({'path': relative, 'source_type': source_type,
                      'package_path': package_path, 'index': index,
                      'total': total, 'dispatch_scope': _dispatch_scope,
                      'dispatch_level': len([part for part in _scope_path.split('/') if part and part != '.'])}, **(details or {})))

        def _static_progress(done, total, current, analyzed, skipped, errors):
            _static_node('INSPECTED', current, 'unknown', '', done, total,
                {'analyzed': analyzed, 'skipped': skipped, 'errors': errors})
            if done == 1 or done % 100 == 0 or done == total:
                self.ui_queue.put(('scan_status',
                    u'STATIC: project res analysis',
                    u'Analyzed: %d; skipped: %d; errors: %d' % (
                        analyzed, skipped, errors),
                    done, total, current, time.time() - started, 1, errors))
        try:
            self.manifest = scan_static_scripts(
                self.res_root, WOTDATA_DIR,
                progress_callback=_static_progress,
                stop_event=self.stop_event,
                full_scan=self.full_scan,
                temp_root=TEMP_DIR,
                node_callback=_static_node,
                dispatcher=self.dispatcher)
            counts = self.manifest.get('counts', {})
            total = int(counts.get('candidates', 0))
            finished = (int(counts.get('analyzed_this_run', 0)) +
                        int(counts.get('unchanged_or_skipped', 0)) +
                        int(counts.get('errors', 0)))
            self.ui_queue.put(('scan_status',
                u'STATIC: project res analysis',
                u'Finished: analyzed %d; skipped %d; errors %d; complete %s' % (
                    int(counts.get('analyzed_this_run', 0)),
                    int(counts.get('unchanged_or_skipped', 0)),
                    int(counts.get('errors', 0)),
                    bool(self.manifest.get('complete'))),
                min(finished, total), total, u'', time.time() - started, 1,
                int(counts.get('errors', 0))))
            self.emit(u'STATIC: finished. Python files (.py/.pyc): %d; analyzed: %d; unchanged/skipped: %d; errors: %d; complete: %s.' % (
                int(counts.get('candidates', 0)),
                int(counts.get('analyzed_this_run', 0)),
                int(counts.get('unchanged_or_skipped', 0)),
                int(counts.get('errors', 0)),
                bool(self.manifest.get('complete'))))
        except Exception:
            self.error = traceback.format_exc()
            self.emit(u'STATIC: fatal analysis error: %s' % to_unicode(self.error[-900:]))


class LiveScanner(threading.Thread):
    """
    Deep, read-only runtime inventory.
    
    The scanner avoids arbitrary game calls and property evaluation. One
    explicitly reviewed BigWorld.player() probe records only object type and
    non-sensitive attribute names. It inventories modules and class metadata,
    inheritance, module references and shallow instance attribute names.
    Potentially sensitive instance values are never collected.
    """
    CORE_MODULE_ORDER = (
     '__builtin__', 'builtins', 'exceptions', 'sys', 'types', 'gc',
     'inspect', 'operator', 'collections', 'weakref', 'copy', 'math',
     'struct', 'itertools', 'functools', 'thread', 'threading', 'Queue',
     'queue', 'marshal', 'imp', 'new', 'array', 'StringIO', 'cStringIO',
     'time', 'datetime', 're', 'os', 'io', 'json', 'logging', 'traceback',
     'BigWorld', 'ResMgr', 'Math', 'GUI', 'Keys', 'Physics', 'SoundGroups',
     'PlayerEvents', 'Account', 'Avatar', 'Vehicle', 'Arena', 'Items',
     'Helpers', 'Constants')
    CORE_ENGINE_MODULES = (
     'BigWorld', 'ResMgr', 'Math', 'GUI', 'Keys', 'Physics', 'SoundGroups',
     'PlayerEvents', 'Account', 'Avatar', 'Vehicle', 'Arena', 'Items',
     'Helpers', 'Constants')
    GAME_MODULE_PREFIXES = ('__builtin__', 'builtins', 'exceptions', 'sys',
     'types', 'gc', 'inspect', 'operator', 'collections', 'weakref',
     'copy', 'math', 'struct', 'itertools', 'functools', 'thread',
     'threading', 'queue', 'marshal', 'imp', 'new', 'array', 'stringio',
     'time', 'datetime', 're', 'os', 'io', 'json', 'logging', 'traceback',
     'physics', 'playerevents',
     'bigworld',
     'resmgr',
     'gui',
     'avatar',
     'vehicle',
     'battle',
     'account',
     'items',
     'helpers',
     'messenger',
     'arena',
     'client',
     'player',
     'constants',
     'soundgroups',
     'tutorial',
     'bootcamp',
     'white_tiger',
     'battle_royale',
     'hangar',
     'crew',
     'quests',
     'dossiers',
     'inventory',
     'vehicles',
     'equipment')
    SENSITIVE_NAME_PARTS = ('password',
     'passwd',
     'token',
     'secret',
     'credential',
     'cookie',
     'session',
     'auth',
     'accountid',
     'account_id',
     'playername',
     'player_id',
     'playerid',
     'nickname',
     'clan_id',
     'clanid',
     'apikey',
     'api_key',
     'privatekey',
     'private_key',
     'username',
     'email')

    def __init__(self, error_reporter, client, stop_event, ui_queue, full_scan = False, wotdata_store = None, client_root = u'', research_progress = None):
        threading.Thread.__init__(self)
        self.daemon = True
        self.error_reporter = error_reporter
        self.client = client
        self.stop_event = stop_event
        self.ui_queue = ui_queue
        self.full_scan = bool(full_scan)
        self.client_root = _text(client_root)
        self.checkpoint_root = os.path.join(WOTDATA_DIR, '_system')
        self.wotdata_store = wotdata_store
        if self.wotdata_store is None and WotDataStore is not None:
            self.wotdata_store = WotDataStore(WOTDATA_DIR)
        self.vfs_files = set()
        self.modules_seen = 0
        self.modules_deep_scanned = 0
        self.objects_saved = 0
        self.relationships_saved = 0
        self.errors = 0
        self.client_disconnected = False
        self.vfs_inspected_sections = set()
        self.research_progress = research_progress

    def _progress_node(self, node_id, name, kind, parent_id, status, level=0, details=None):
        if self.research_progress is not None:
            try:
                details = dict(details or {})
                if node_id.startswith('runtime.module:'):
                    details['dispatch_scope'] = 'runtime'
                    details['dispatch_level'] = int(level or 2)
                elif node_id.startswith('vfs.path:'):
                    details['dispatch_scope'] = 'vfs'
                    details['dispatch_level'] = int(level)
                self.research_progress.update(node_id, name, kind, parent_id,
                                              status, level, details)
            except Exception:
                self.emit(u'WARNING: live progress update failed for %s.' % to_unicode(node_id))

    def _checkpoint_path(self, name):
        directory = os.path.join(self.checkpoint_root, 'checkpoints')
        if not os.path.isdir(directory):
            os.makedirs(directory)
        return os.path.join(directory, name)

    def _write_checkpoint(self, name, payload):
        path = self._checkpoint_path(name)
        _atomic_write(path, _json_bytes(payload))

    def emit(self, message):
        self.ui_queue.put(('log', message))

    def emit_status(self, stage, detail = u'', completed = 0, total = 0, current_file = u'', elapsed = 0.0, workers = 0, slow_count = 0):
        self.ui_queue.put(('scan_status',
         stage,
         detail,
         completed,
         total,
         current_file,
         elapsed,
         workers,
         slow_count))

    def _remote_exec(self, script):
        command = 'exec(%r)' % script
        try:
            response = self.client.request(command)
        except (socket.error, socket.timeout) as exc:
            self.client_disconnected = True
            self.emit(u'REPL transport failure; pausing research without changing the game client: %s' % to_unicode(exc))
            # A REPL transport failure ends this Full Scan. A later Full Scan
            # always starts again from the top-level roots.
            raise
        return self._decode_json_response(response)

    def _decode_json_response(self, response):
        text = to_unicode(response).strip()
        if not text:
            raise ValueError('Empty JSON response from REPL')
        try:
            return json.loads(text)
        except Exception:
            pass

        for line in reversed(text.splitlines()):
            line = line.strip()
            if not line:
                continue
            try:
                return json.loads(line)
            except Exception:
                continue

        raise ValueError('REPL did not return valid JSON: %s' % text[:500])

    def _get_runtime_environment(self):
        """Read process/runtime metadata without collecting environment values."""
        script = '''
import os, sys, json
try:
    import platform
except Exception:
    platform = None

def _safe_text(value):
    try:
        return unicode(value)
    except Exception:
        try:
            return str(value)
        except Exception:
            return '<unavailable>'

def _safe_list(values):
    result = []
    for value in values:
        result.append(_safe_text(value))
    return result

def _safe_hook_rows(values):
    result = []
    for index, value in enumerate(values):
        try:
            cls = value if isinstance(value, type) else type(value)
            module_name = _safe_text(getattr(cls, "__module__", "") or "")
            class_name = _safe_text(getattr(cls, "__name__", "") or "")
            result.append({
                "index": int(index),
                "type": (module_name + "." + class_name).strip("."),
                "doc": _safe_text(getattr(cls, "__doc__", "") or "")[:1000]
            })
        except Exception:
            result.append({"index": int(index), "type": "unknown", "doc": ""})
    return result

_environment = {
    'python_version': _safe_text(sys.version),
    'python_version_info': list(getattr(sys, 'version_info', ())),
    'platform': _safe_text(sys.platform),
    'os_name': _safe_text(os.name),
    'executable': _safe_text(getattr(sys, 'executable', '')),
    'process_id': int(os.getpid()),
    'prefix': _safe_text(getattr(sys, 'prefix', '')),
    'exec_prefix': _safe_text(getattr(sys, 'exec_prefix', '')),
    'current_working_directory': _safe_text(os.getcwd()),
    'sys_path': _safe_list(getattr(sys, 'path', [])),
    'sys_meta_path': _safe_hook_rows(getattr(sys, 'meta_path', [])),
    'sys_path_hooks': _safe_hook_rows(getattr(sys, 'path_hooks', [])),
    'builtin_module_names': sorted(_safe_list(getattr(sys, 'builtin_module_names', ()))),
    'loaded_module_count': len(getattr(sys, 'modules', {})),
    'environment_variable_names': sorted(_safe_list(os.environ.keys())),
    'byteorder': _safe_text(getattr(sys, 'byteorder', '')),
    'default_encoding': _safe_text(sys.getdefaultencoding()),
    'filesystem_encoding': _safe_text(getattr(sys, 'getfilesystemencoding', lambda: '')()),
    'recursion_limit': sys.getrecursionlimit()
}
try:
    _environment['maxint'] = int(sys.maxint)
except Exception:
    pass
try:
    _environment['check_interval'] = int(sys.getcheckinterval())
except Exception:
    pass
if platform is not None:
    for _key, _fn in (('system', platform.system),
                      ('release', platform.release),
                      ('machine', platform.machine),
                      ('architecture', platform.architecture),
                      ('python_implementation', platform.python_implementation)):
        try:
            _value = _fn()
            if _key == 'architecture':
                _value = list(_value)
            _environment[_key] = _safe_text(_value)
        except Exception:
            pass
# Read version-like scalar constants only; never call BigWorld functions.
_bw = sys.modules.get('BigWorld')
if _bw is not None:
    _bw_dict = vars(_bw)
    _build = {}
    for _key in ('VERSION', 'version', 'CLIENT_VERSION',
                 'clientVersion', 'buildVersion', 'gameVersion'):
        _value = _bw_dict.get(_key)
        if isinstance(_value, (str, unicode, int, float, bool)):
            _build[_key] = _safe_text(_value)
    _environment['bigworld_version_constants'] = _build
print(json.dumps(_environment))
'''
        try:
            result = self._remote_exec(script)
            if isinstance(result, dict):
                self.runtime_environment = result
                if self.wotdata_store is not None:
                    self.wotdata_store.save_runtime_environment(result)
                self.emit(u'REPL: runtime baseline captured; Python=%s; platform=%s; loaded modules=%s.' % (
                    _text(result.get('python_version')).splitlines()[0][:80],
                    _text(result.get('platform')),
                    _text(result.get('loaded_module_count'))))
                return result
            self.errors += 1
            self.error_reporter.save_error(
                'RUNTIME_ENVIRONMENT_RESPONSE', 'python_runtime',
                'Unexpected runtime metadata response: %r' % (result,))
        except Exception:
            self.errors += 1
            self.error_reporter.save_error(
                'RUNTIME_ENVIRONMENT', 'python_runtime', traceback.format_exc())
        return {}

    def _get_module_inventory(self):
        """Inventory already-loaded modules without importing new client code."""
        script = '\nimport sys, json\n_client_root = %s\n_prefixes = %s\n_limit = %d\n_rows = []\n_seen = set()\n_none_count = 0\n_truncated = False\n_root = _client_root.replace(chr(92), "/").rstrip("/").lower()\n_root_parent = _root.rsplit("/", 1)[0] if _root.rsplit("/", 1)[-1] == "res" else ""\nfor _name, _module in list(sys.modules.items()):\n    try:\n        _name = unicode(_name).encode("utf-8", "replace") if isinstance(_name, unicode) else str(_name)\n    except Exception:\n        continue\n    _name_parts = _name.replace(chr(92), ".").replace("/", ".").lower().split(".")\n    if _name_parts and _name_parts[0] in ("mods", "res_mods"):\n        continue\n    if not _name or _name in _seen:\n        continue\n    _seen.add(_name)\n    if _module is None:\n        _none_count += 1\n        continue\n    try:\n        _path = getattr(_module, "__file__", "") or ""\n    except Exception:\n        _path = ""\n    try:\n        _path_text = _path.encode("utf-8", "replace") if isinstance(_path, unicode) else str(_path)\n    except Exception:\n        _path_text = ""\n    _normalized = _path_text.replace(chr(92), "/").lower()\n    _relative = _normalized\n    if _root and (_normalized == _root or _normalized.startswith(_root + "/")):\n        _relative = _normalized[len(_root):].lstrip("/")\n    elif _root_parent and _normalized.startswith(_root_parent + "/"):\n        _relative = _normalized[len(_root_parent):].lstrip("/")\n    else:\n        _relative = _normalized.lstrip("/")\n    _parts = [part for part in _relative.split("/") if part and part != "."]\n    if _parts and _parts[0] in ("mods", "res_mods"):\n        continue\n    _lower_name = _name.lower()\n    _game = ("/scripts/" in ("/" + _normalized + "/") or\n             any(_lower_name == p or _lower_name.startswith(p + ".") or\n                 _lower_name.startswith(p + "_") for p in _prefixes) or\n             _lower_name in ("bigworld", "resmgr", "math", "keys", "gui"))\n    if _limit and len(_rows) >= _limit:\n        _truncated = True\n        break\n    _rows.append({"name": _name, "path": _path_text[:1000], "game": bool(_game)})\n_rows.sort(key=lambda x: x["name"].lower())\nprint(json.dumps({"modules": _rows, "truncated": _truncated,\n                  "none_module_entries": _none_count}, ensure_ascii=True))\n' % (repr(self.client_root), repr(list(self.GAME_MODULE_PREFIXES)), int(MAX_REPL_MODULES))
        return self._remote_exec(script)

    def _save_core_discovery(self, modules, truncated=False, none_module_entries=0):
        """Persist core availability without treating unloaded modules as absent."""
        directory = os.path.join(WOTDATA_DIR, '_system', 'runtime_discovery')
        if not os.path.isdir(directory):
            os.makedirs(directory)
        loaded = dict((item.get('name'), item) for item in modules
                      if isinstance(item, dict) and item.get('name'))
        core_rows = []
        for name in self.CORE_ENGINE_MODULES:
            item = loaded.get(name)
            core_rows.append({
                'name': name,
                'status': ('LOADED' if item else ('UNKNOWN_INCOMPLETE_INVENTORY' if truncated else 'NOT_LOADED_AT_SCAN')),
                'path': _text(item.get('path', '')) if item else ''
            })
        runtime_names = [
            '__builtin__', 'exceptions', 'sys', 'types', 'gc', 'inspect',
            'operator', 'collections', 'weakref', 'copy', 'math', 'struct',
            'itertools', 'functools', 'thread', 'threading', 'Queue',
            'marshal', 'imp', 'new', 'array', 'StringIO', 'cStringIO',
            'time', 'datetime', 're', 'os', 'io', 'json', 'logging',
            'traceback'
        ]
        runtime_rows = []
        for name in runtime_names:
            item = loaded.get(name)
            runtime_rows.append({
                'name': name,
                'status': ('LOADED' if item else ('UNKNOWN_INCOMPLETE_INVENTORY' if truncated else 'NOT_LOADED_AT_SCAN')),
                'path': _text(item.get('path', '')) if item else ''
            })
        payload = {
            'schema_version': 1,
            'captured_at': now_string(),
            'source': 'live_REPL_sys.modules',
            'inventory_truncated': bool(truncated),
            'none_module_entries': int(none_module_entries or 0),
            'loaded_module_entries': len(modules),
            'core_modules': core_rows,
            'python_runtime_modules': runtime_rows,
            'interpretation': (
                'NOT_LOADED_AT_SCAN is not proof that a module or API is absent; '
                'native or lazily exposed APIs may not appear in sys.modules.')
        }
        json_path = os.path.join(directory, 'core_module_inventory.json')
        md_path = os.path.join(directory, 'core_module_inventory.md')
        _atomic_write(json_path, json.dumps(
            payload, ensure_ascii=True, sort_keys=True, indent=2).encode('utf-8'))
        lines = [
            '# Python Runtime and BigWorld Core Inventory',
            '',
            'Captured: %s' % payload['captured_at'],
            '',
            'Loaded module records: %d; sys.modules None placeholders skipped: %d.' % (
                payload['loaded_module_entries'], payload['none_module_entries']),
            '',
            payload['interpretation'],
            '',
            '## BigWorld and engine modules',
            ''
        ]
        for item in core_rows:
            lines.append('- **%s** — %s%s' % (
                item['name'], item['status'],
                ('; path: ' + item['path']) if item['path'] else ''))
        lines.extend(['', '## Python runtime modules', ''])
        for item in runtime_rows:
            lines.append('- **%s** — %s%s' % (
                item['name'], item['status'],
                ('; path: ' + item['path']) if item['path'] else ''))
        lines.append('')
        _atomic_write(md_path, ('\n'.join(lines)).encode('utf-8'))
        self._write_checkpoint('core_discovery.json', payload)
        return json_path

    def _build_module_scan_script(self, module_names):
        script = '\nimport sys, types, json\n_names = %s\n_max_objects = %d\n_sensitive = %s\n_output = []\n\ndef _safe_text(value, limit):\n    try:\n        if value is None:\n            return ""\n        if isinstance(value, unicode):\n            result = value\n        else:\n            result = unicode(value, "utf-8", "replace")\n        return result[:limit]\n    except Exception:\n        try:\n            return str(value)[:limit]\n        except Exception:\n            return "<unavailable>"\n\ndef _type_name(value):\n    try:\n        cls = type(value)\n        module_name = getattr(cls, "__module__", "") or ""\n        name = getattr(cls, "__name__", "") or str(cls)\n        return _safe_text(module_name + "." + name, 300)\n    except Exception:\n        return "unknown"\n\ndef _safe_doc(value):\n    try:\n        return _safe_text(getattr(value, "__doc__", "") or "", 2000)\n    except Exception:\n        return ""\n\ndef _safe_signature(value):\n    try:\n        target = getattr(value, "im_func", value)\n        code = getattr(target, "func_code", None)\n        if code is None:\n            code = getattr(target, "__code__", None)\n        if code is None:\n            return ""\n        names = list(code.co_varnames[:code.co_argcount])\n        flags = code.co_flags\n        pos = code.co_argcount\n        if flags & 4 and len(code.co_varnames) > pos:\n            names.append("*" + code.co_varnames[pos])\n            pos += 1\n        if flags & 8 and len(code.co_varnames) > pos:\n            names.append("**" + code.co_varnames[pos])\n        defaults = getattr(target, "func_defaults", None)\n        if defaults:\n            count = min(len(defaults), len(names))\n            start = len(names) - count\n            for index in range(start, len(names)):\n                names[index] += "=" + _safe_text(defaults[index], 80)\n        return "(" + ", ".join(names) + ")"\n    except Exception:\n        return ""\n\ndef _safe_signature_details(value):\n    """Read Python code metadata; never invoke the callable."""\n    try:\n        target = getattr(value, "im_func", value)\n        code = getattr(target, "func_code", None)\n        if code is None:\n            code = getattr(target, "__code__", None)\n        if code is None:\n            return {"kind": "native_callable",\n                    "callable_type": _type_name(value),\n                    "doc_signature": _safe_doc(value)}\n        defaults = getattr(target, "func_defaults", None)\n        if defaults is None:\n            defaults = getattr(target, "__defaults__", None)\n        safe_defaults = []\n        for default in list(defaults or ()):\n            if default is None or isinstance(default, (bool, int, float, str, unicode)):\n                safe_defaults.append(_safe_text(default, 80))\n            else:\n                safe_defaults.append("<default:" + _type_name(default) + ">")\n        result = {\n            "kind": "python_code_object",\n            "arg_count": int(code.co_argcount),\n            "argument_names": list(code.co_varnames[:code.co_argcount]),\n            "defaults": safe_defaults,\n            "varargs": bool(code.co_flags & 4),\n            "varkw": bool(code.co_flags & 8),\n            "filename": _safe_text(getattr(code, "co_filename", ""), 1000),\n            "first_line": int(getattr(code, "co_firstlineno", 0) or 0),\n            "code_flags": int(code.co_flags)\n        }\n        kwonly = getattr(code, "co_kwonlyargcount", None)\n        if kwonly is not None:\n            result["kwonly_arg_count"] = int(kwonly)\n        return result\n    except Exception:\n        return {"kind": "signature_metadata_unavailable"}\n\ndef _add(rows, qualified, name, kind, module_name, doc="", signature="",\n         repr_text="", attributes=None):\n    if _max_objects and len(rows) >= _max_objects:\n        return\n    rows.append({\n        "qualified_name": _safe_text(qualified, 1000),\n        "name": _safe_text(name, 300),\n        "kind": kind,\n        "module": _safe_text(module_name, 500),\n        "doc": _safe_text(doc, 2000),\n        "signature": _safe_text(signature, 1000),\n        "repr_text": _safe_text(repr_text, 500),\n        "attributes": attributes or {},\n        "source": "REPL",\n        "status": "INSPECTED",\n        "verification_status": "INSPECTED",\n        "evidence_type": "RUNTIME_INTROSPECTION"\n    })\n\ndef _is_class(value):\n    try:\n        return isinstance(value, type) or isinstance(value, types.ClassType)\n    except Exception:\n        return isinstance(value, type)\n\ndef _is_function(value):\n    allowed = [\n        types.FunctionType, types.BuiltinFunctionType,\n        types.BuiltinMethodType\n    ]\n    try:\n        allowed.append(types.MethodType)\n    except Exception:\n        pass\n    try:\n        allowed.append(types.UnboundMethodType)\n    except Exception:\n        pass\n    try:\n        return isinstance(value, tuple(allowed))\n    except Exception:\n        return False\n\ndef _is_sensitive(name):\n    lower = _safe_text(name, 300).lower()\n    return any(part in lower for part in _sensitive)\n\n_forbidden_objects = set()\n_bw_module = sys.modules.get("BigWorld")\nif _bw_module is not None:\n    try:\n        _bw_namespace = vars(_bw_module)\n        for _forbidden_name in ("quit", "restartGame", "disconnect", "resetEntityManager", "clearAllSpaces"):\n            if _forbidden_name in _bw_namespace:\n                _forbidden_objects.add(id(_bw_namespace[_forbidden_name]))\n    except Exception:\n        pass\n\ndef _is_forbidden_bigworld_value(module_name, name, value):\n    forbidden = ("quit", "restartgame", "disconnect", "resetentitymanager", "clearallspaces")\n    if module_name == "BigWorld" and _safe_text(name, 300).lower() in forbidden:\n        return True\n    if id(value) in _forbidden_objects:\n        return True\n    if not _is_function(value):\n        return False\n    try:\n        origin = _safe_text(getattr(value, "__module__", "") or "", 100).lower()\n        target = _safe_text(getattr(value, "__name__", "") or "", 100).lower()\n        return origin == "bigworld" and target in forbidden\n    except Exception:\n        return False\n\nfor _module_name in _names:\n    _module = sys.modules.get(_module_name)\n    if _module is None:\n        continue\n    try:\n        _namespace = vars(_module)\n    except Exception:\n        _namespace = {}\n    _rows = []\n    _rels = []\n    _module_path = _safe_text(_namespace.get("__file__", ""), 1000)\n    _module_doc = _safe_doc(_module)\n    _module_attr_names = [\n        str(key) for key, value in _namespace.items()\n        if (not str(key).startswith("__") and\n            not _is_forbidden_bigworld_value(_module_name, key, value))\n    ]\n    _module_attrs = sorted(_module_attr_names)[:300]\n    _add(\n        _rows, _module_name, _module_name, "module",\n        _module_name, _module_doc, "",\n        _module_path,\n        {"attribute_names": _module_attrs,\n         "attribute_count": len(_module_attr_names)}\n    )\n\n    for _key, _value in list(_namespace.items()):\n        _key_text = _safe_text(_key, 300)\n        if _is_forbidden_bigworld_value(_module_name, _key, _value):\n            continue\n        if _key_text.startswith("__") or _key == "__builtins__":\n            continue\n        _qualified = _module_name + "." + _key_text\n        if (_is_sensitive(_key) and\n                not isinstance(_value, types.ModuleType) and\n                not _is_class(_value) and not _is_function(_value)):\n            _add(_rows, _qualified, _key_text, "redacted_sensitive",\n                 _module_name, "", "", "",\n                 {"value_collected": False, "value_type": _type_name(_value)})\n            continue\n        if isinstance(_value, types.ModuleType):\n            _target = _safe_text(getattr(_value, "__name__", _key), 500)\n            _rels.append({\n                "source_name": _module_name,\n                "target_name": _target,\n                "relation_type": "IMPORTS",\n                "evidence": "Runtime module namespace reference",\n                "source_file": "REPL",\n                "line_number": 0\n            })\n            continue\n\n        if _is_class(_value):\n            _bases = []\n            try:\n                for _base in getattr(_value, "__bases__", ()):\n                    _base_name = getattr(_base, "__module__", "") + "." + \\\n                                 getattr(_base, "__name__", str(_base))\n                    _bases.append(_safe_text(_base_name, 500))\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _base_name,\n                        "relation_type": "INHERITS",\n                        "evidence": "Runtime class __bases__",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n            except Exception:\n                pass\n            try:\n                _class_dict = vars(_value)\n            except Exception:\n                _class_dict = {}\n            _class_attr_names = [\n                str(key) for key, value in _class_dict.items()\n                if (not str(key).startswith("__") and\n                    not _is_forbidden_bigworld_value(_module_name, key, value))\n            ]\n            _class_attrs = sorted(_class_attr_names)[:300]\n            _add(\n                _rows, _qualified, _key, "class",\n                _module_name, _safe_doc(_value), "",\n                "", {"bases": _bases, "attribute_names": _class_attrs,\n                     "attribute_count": len(_class_attr_names)}\n            )\n\n            for _member_name, _member in list(_class_dict.items()):\n                if _is_forbidden_bigworld_value(_module_name, _member_name, _member):\n                    continue\n                if str(_member_name).startswith("__"):\n                    continue\n                if isinstance(_member, staticmethod) or isinstance(_member, classmethod):\n                    try:\n                        _member = _member.__get__(None, _value)\n                    except Exception:\n                        continue\n                _member_qname = _qualified + "." + str(_member_name)\n                if _is_function(_member):\n                    _add(\n                        _rows, _member_qname, _member_name, "method",\n                        _module_name, _safe_doc(_member),\n                        _safe_signature(_member), "",\n                        {"owner_class": _qualified, "signature_details": _safe_signature_details(_member)}\n                    )\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _member_qname,\n                        "relation_type": "DECLARES_METHOD",\n                        "evidence": "Runtime class dictionary",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n                elif isinstance(_member, property):\n                    _add(\n                        _rows, _member_qname, _member_name, "property",\n                        _module_name, _safe_doc(_member), "", "",\n                        {"owner_class": _qualified,\n                         "has_getter": bool(_member.fget),\n                         "has_setter": bool(_member.fset),\n                         "has_deleter": bool(_member.fdel)}\n                    )\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _member_qname,\n                        "relation_type": "DECLARES_PROPERTY",\n                        "evidence": "Runtime property descriptor",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n            continue\n\n        if _is_function(_value):\n            _add(\n                _rows, _qualified, _key, "function",\n                _module_name, _safe_doc(_value),\n                _safe_signature(_value), "",\n                {"callable": True, "signature_details": _safe_signature_details(_value)}\n            )\n            continue\n\n        if isinstance(_value, (str, int, float, bool, type(None))):\n            _simple_repr = _safe_text(_value, 200)\n            _add(\n                _rows, _qualified, _key, "constant",\n                _module_name, "", "", _simple_repr,\n                {"value_type": _type_name(_value)}\n            )\n            continue\n\n        # Inspect only an already-present module global instance. Do not\n        # invoke properties, methods, descriptors or custom repr functions.\n        _value_type = _type_name(_value)\n        if _value_type.startswith(("builtins.", "__builtin__.", "exceptions.")):\n            continue\n        try:\n            _instance_dict = object.__getattribute__(_value, "__dict__")\n        except Exception:\n            _instance_dict = None\n        if isinstance(_instance_dict, dict):\n            _instance_attr_names = []\n            for _attr_name, _attr_value in list(_instance_dict.items()):\n                if _is_sensitive(_attr_name):\n                    continue\n                _instance_attr_names.append({\n                    "name": _safe_text(_attr_name, 200),\n                    "type": _type_name(_attr_value)\n                })\n                if len(_instance_attr_names) >= 100:\n                    break\n            _add(\n                _rows, _qualified, _key, "runtime_instance",\n                _module_name, "", "", "",\n                {"class": _value_type,\n                 "attribute_names": _instance_attr_names,\n                 "attribute_count": len(_instance_dict)}\n            )\n            _rels.append({\n                "source_name": _module_name,\n                "target_name": _value_type,\n                "relation_type": "EXPOSES_RUNTIME_INSTANCE",\n                "evidence": "Instance found in module global namespace",\n                "source_file": "REPL",\n                "line_number": 0\n            })\n\n    # Full Scan is structural: no discovered runtime callable is invoked.

    _output.append({\n        "module": _module_name,\n        "path": _module_path,\n        "objects": _rows,\n        "relationships": _rels,\n        "truncated": bool(_max_objects and len(_rows) >= _max_objects)\n    })\n\nprint(json.dumps(_output, ensure_ascii=True))\n' % (json.dumps(module_names), int(MAX_REPL_OBJECTS_PER_MODULE), repr(list(self.SENSITIVE_NAME_PARTS)))
        return script

    def _save_batch(self, source_path, file_type, objects, relationships, examples, raw_payload):
        """Update lightweight counters only; persistent facts are written by WotDataStore."""
        if self.stop_event.is_set():
            return
        self.objects_saved += len(objects or [])
        self.relationships_saved += len(relationships or [])

    def _save_module_inventory(self, modules):
        batch_size = 200
        for start in range(0, len(modules), batch_size):
            if self.stop_event.is_set():
                return
            batch = modules[start:start + batch_size]
            objects = []
            relationships = []
            for item in batch:
                name = item.get('name', '')
                if not name:
                    continue
                qname = 'runtime.modules.' + name
                objects.append({'qualified_name': qname,
                 'name': name,
                 'kind': 'loaded_module',
                 'module': name,
                 'doc': 'Module present in sys.modules at scan time.',
                 'signature': '',
                 'repr_text': item.get('path', ''),
                 'attributes': {'module_path': item.get('path', ''),
                                'game_module': bool(item.get('game'))},
                 'status': 'DISCOVERED', 'verification_status': 'DISCOVERED',
                 'source': 'REPL',
                 'status': 'DISCOVERED', 'verification_status': 'DISCOVERED'})
                relationships.append({'source_name': 'runtime.modules',
                 'target_name': name,
                 'relation_type': 'LOADED_MODULE',
                 'evidence': 'sys.modules inventory',
                 'source_file': 'REPL',
                 'line_number': 0})

            self._save_batch('REPL://module-index/batch-%05d' % (start // batch_size), '.py', objects, relationships, [], {'modules': batch})

    def _save_module_result(self, item):
        module_name = item.get('module', '')
        if not module_name:
            return
        objects = item.get('objects', [])
        relationships = item.get('relationships', [])
        for rel in relationships:
            rel['source_file'] = 'REPL://module/' + module_name

        for obj in objects:
            obj['source_file'] = 'REPL://module/' + module_name

        examples = [{'object_name': module_name,
          'code': 'Runtime introspection; no discovered callable was invoked.',
          'source_file': 'REPL://module/' + module_name,
          'line_number': 0,
          'context': 'Objects: %d; relationships: %d; truncated: %s' % (len(objects), len(relationships), bool(item.get('truncated'))),
          'evidence_type': 'RUNTIME_INVENTORY',
          'confidence': 1.0}]
        self._save_batch('REPL://module/' + module_name, '.py', objects, relationships, examples, item)
        if self.wotdata_store is not None:
            self.wotdata_store.save_runtime_module(item, update_index=False)

    def _scan_structural_registries(self):
        """Inventory component/entity registry names and indices, never leaf values."""
        registry_paths = ('scripts/components.xml', 'scripts/entities.xml')
        directory = os.path.join(WOTDATA_DIR, '_system', 'runtime_discovery', 'structural_registries')
        if not os.path.isdir(directory):
            os.makedirs(directory)
        graph = (self.wotdata_store.research_graph
                 if self.wotdata_store is not None else None)
        for registry_path in registry_paths:
            if self.stop_event.is_set():
                return
            script = '''
import sys, json
_path = %s
_out = {"path": _path, "nodes": [], "status": "DISCOVERED", "error": ""}
_ResMgr = sys.modules.get("ResMgr")
if _ResMgr is None:
    _out["status"] = "UNAVAILABLE"
    _out["error"] = "ResMgr is not already loaded"
else:
    try:
        _root = _ResMgr.openSection(_path)
        if _root is None:
            raise RuntimeError("openSection returned None")
        _stack = [(_root, "", "", 0)]
        while _stack:
            _section, _parent_path, _parent_index_path, _depth = _stack.pop()
            _children = []
            for _index in range(len(_section)):
                _child = _section.child(_index)
                _name = unicode(_child.name)
                _node_path = (_parent_path + "/" if _parent_path else "") + _name
                _index_path = (_parent_index_path + "/" if _parent_index_path else "") + str(_index)
                _out["nodes"].append({
                    "name": _name, "path": _node_path,
                    "parent_path": _parent_path,
                    "parent_index_path": _parent_index_path,
                    "index_path": _index_path,
                    "index": int(_index), "depth": int(_depth + 1),
                    "child_count": int(len(_child))
                })
                _children.append((_child, _node_path, _index_path, _depth + 1))
                if len(_out["nodes"]) >= %d:
                    raise RuntimeError("Structural registry node limit reached")
            _stack.extend(reversed(_children))
        _out["status"] = "ENUMERATED"
    except Exception as _exc:
        _out["status"] = "PARTIAL" if _out["nodes"] else "FAILED"
        _out["error"] = unicode(type(_exc).__name__) + ": " + unicode(_exc)[:1000]
print(json.dumps(_out, ensure_ascii=True))
''' % (repr(_text(registry_path)), int(MAX_REPL_VFS_ENTRIES_PER_DIRECTORY) * 10 or 500000)
            try:
                result = self._remote_exec(script)
                if not isinstance(result, dict):
                    raise ValueError('Unexpected structural registry response')
            except Exception:
                result = {'path': registry_path, 'nodes': [],
                          'status': 'FAILED',
                          'error': to_unicode(traceback.format_exc()[-1000:])}
            json_path = os.path.join(directory, _safe_id(registry_path) + '.json')
            _atomic_write(json_path, _json_bytes(result))
            nodes = result.get('nodes', []) or []
            if result.get('status') != 'ENUMERATED':
                self.errors += 1
                self.error_reporter.save_error(
                    'STRUCTURAL_REGISTRY', registry_path,
                    result.get('error') or result.get('status'))
            if graph is not None:
                root_id = 'contract.registry:' + registry_path
                try:
                    graph.supersede_outgoing(root_id)
                    graph.add_node(
                        root_id, registry_path, 'structural_registry',
                        'live_REPL', result.get('status', 'UNKNOWN'),
                        {'node_count': len(nodes)},
                        'DataSection names, indices and child counts only; no scalar values read.')
                    scripts_id = 'vfs.path:scripts'
                    registry_file_id = 'vfs.path:' + registry_path
                    graph.add_node(
                        scripts_id, 'scripts', 'vfs_directory',
                        'vfs', 'DISCOVERED_PATH_ONLY',
                        {'path': 'scripts'},
                        'Known VFS parent of the explicitly opened structural registry.')
                    graph.add_edge(
                        'root:vfs', scripts_id, 'CONTAINS',
                        'The registry path is rooted under the VFS scripts namespace.',
                        source='live_REPL', status='OBSERVED')
                    graph.add_node(
                        registry_file_id, registry_path, 'vfs_file',
                        'vfs', 'INSPECTED',
                        {'path': registry_path, 'structural_only': True},
                        'ResMgr.openSection succeeded; only DataSection child names and indices were enumerated.')
                    graph.add_edge(
                        scripts_id, registry_file_id, 'CONTAINS',
                        'The structural registry path is a child of the scripts VFS directory.',
                        source='live_REPL', status='OBSERVED')
                    graph.add_node(
                        root_id, registry_path, 'structural_registry',
                        'live_REPL', result.get('status', 'UNKNOWN'),
                        {'node_count': len(nodes)},
                        'DataSection hierarchy derived from this VFS registry file; scalar leaf values were not read.')
                    graph.add_edge(
                        registry_file_id, root_id, 'DESCRIBES',
                        'ResMgr.openSection enumerated this file as a DataSection hierarchy.',
                        source='live_REPL', status='OBSERVED')
                    node_ids = {}
                    for node in nodes:
                        index_path = _text(node.get('index_path'))
                        source_id = root_id + '#' + index_path
                        parent_index_path = _text(node.get('parent_index_path'))
                        parent_id = (node_ids.get(parent_index_path)
                                     if parent_index_path else root_id)
                        graph.add_node(
                            source_id, node.get('name', ''),
                            'registry_section', 'live_REPL', 'ENUMERATED',
                            {'path': node.get('path', ''),
                             'parent_path': node.get('parent_path', ''),
                             'index_path': index_path,
                             'index': node.get('index'),
                             'depth': node.get('depth'),
                             'child_count': node.get('child_count')},
                            'Observed DataSection child(index), name and child count.')
                        if parent_id:
                            graph.add_edge(
                                parent_id, source_id, 'CONTAINS',
                                'Observed child(index) relationship; index path preserves duplicate names.',
                                source_kind='registry_section',
                                target_kind='registry_section',
                                source='live_REPL', status='OBSERVED')
                        if self.research_progress is not None:
                            self.research_progress.update(
                                source_id, node.get('name', ''),
                                'registry_section', 'architecture.registries',
                                'ENUMERATED', int(node.get('depth', 0) or 0),
                                {'registry': registry_path,
                                 'path': node.get('path', ''),
                                 'index_path': index_path,
                                 'child_count': node.get('child_count')})
                        node_ids[index_path] = source_id
                except Exception:
                    self.emit(u'WARNING: could not add %s to the research graph: %s' % (
                        to_unicode(registry_path),
                        to_unicode(traceback.format_exc()[-500:])))
            self.emit(u'REPL: structural registry %s: %d nodes; status=%s.' % (
                to_unicode(registry_path), len(nodes),
                to_unicode(result.get('status'))))
        return True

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
                    request_directories = [path for path in request_directories
                        if ((_text(path).strip('/').count('/') + 1
                             if _text(path).strip('/') else 1) == _batch_depth)]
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
                    # Some client builds do not expose readDirectory('') even
                    # though their known namespaces are readable. Preserve the
                    # warning, then continue with the fallback roots.
                    root_discovery_error = _text(error)[:1000]
                    self.errors += 1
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
        final_status = ('stopped' if self.stop_event.is_set() else
                        'partial' if failed_paths or pending_count else 'complete')
        self.emit(u'REPL: VFS inventory ended. Directories processed: %d; not reached: %d; errors: %d.%s' % (
            completed, pending_count + len(failed_paths), failures,
            u' Root listing unavailable; known-root fallback was used.'
            if root_discovery_error else u''))

    def run_safe_signature_probes(self):
        """Probe only explicitly reviewed, read-only native getters with zero arguments."""
        if self.stop_event.is_set():
            return {'attempted': 0, 'parsed': 0, 'errors': 0,
                    'skipped': 'Scan stopped'}
        if self.client_disconnected:
            return {'attempted': 0, 'parsed': 0, 'errors': 0,
                    'skipped': 'REPL disconnected'}
        from signature_probe_worker import (PARSER_VERSION,
                                            parse_typeerror_signature)
        targets = [
            ('ResMgr', 'isFile'),
            ('ResMgr', 'isDir'),
            ('ResMgr', 'openSection'),
            ('ResMgr', 'resolveToAbsolutePath'),
            ('BigWorld', 'isKeyDown'),
            ('BigWorld', 'wg_getHardPointMatrix'),
            ('BigWorld', 'wg_collideSegment'),
            ('BigWorld', 'getGraphicsSetting')
        ]
        script = '''
import sys, types, traceback, json
_targets = %r
_rows = []
for _module_name, _member_name in _targets:
    _row = {'module': _module_name, 'member': _member_name,
            'target': _module_name + '.' + _member_name}
    _module = sys.modules.get(_module_name)
    if _module is None:
        _row['status'] = 'MODULE_NOT_LOADED'
        _rows.append(_row)
        continue
    try:
        _target = vars(_module).get(_member_name)
    except Exception:
        _target = None
    if _target is None:
        _row['status'] = 'NOT_EXPORTED'
        _rows.append(_row)
        continue
    try:
        _row['callable_type'] = type(_target).__name__
        _row['doc'] = str(getattr(_target, '__doc__', '') or '')[:4000]
    except Exception:
        _row['doc'] = ''
    if (not callable(_target) or isinstance(_target, (types.FunctionType,
            types.MethodType, type))):
        _row['status'] = 'SKIPPED_NOT_NATIVE_CALLABLE'
        _rows.append(_row)
        continue
    _doc = _row.get('doc', '')
    if '(' in _doc and ')' in _doc:
        _row['status'] = 'DOC_SIGNATURE_AVAILABLE'
        _rows.append(_row)
        continue
    try:
        # This is an intentionally incomplete zero-argument call, and only
        # for the reviewed read-only target allowlist above. No dummy values,
        # constructors, setters, callbacks or arbitrary discovered functions.
        _target()
        _row['status'] = 'ZERO_ARGUMENT_CALL_SUCCEEDED'
    except Exception as _exc:
        _row['status'] = 'EXCEPTION'
        _row['error_type'] = type(_exc).__name__
        try:
            _row['error_message'] = str(_exc)[:12000]
        except Exception:
            _row['error_message'] = '<unavailable>'
        # Capture traceback metadata only; never serialize frame locals.
        _row['traceback'] = traceback.format_exc()[:12000]
    _rows.append(_row)
print(json.dumps(_rows))
''' % (targets,)
        self.emit(u'REPL: probing a small allowlist of read-only native getters for binding-level TypeError signatures.')
        try:
            rows = self._remote_exec(script)
        except Exception:
            self.error_reporter.save_error(
                'SIGNATURE_PROBE_TRANSPORT', 'native_read_only_allowlist',
                traceback.format_exc())
            return {'attempted': 0, 'parsed': 0, 'errors': 1}
        if not isinstance(rows, list):
            self.error_reporter.save_error(
                'SIGNATURE_PROBE_RESPONSE', 'native_read_only_allowlist',
                'Unexpected signature probe response: %r' % (rows,))
            return {'attempted': 0, 'parsed': 0, 'errors': 1}
        attempted = parsed_count = errors = 0
        for row in rows:
            if not isinstance(row, dict):
                continue
            status = _text(row.get('status'))
            target = _text(row.get('target'))
            if status == 'EXCEPTION':
                attempted += 1
                parsed = parse_typeerror_signature(
                    target, row.get('error_type', ''),
                    row.get('error_message', ''),
                    row.get('traceback', ''))
                parsed.update({
                    'probe_status': status,
                    'callable_type': _text(row.get('callable_type')),
                    'doc': _text(row.get('doc'))[:4000],
                    'probe_policy': 'EXPLICIT_READ_ONLY_NATIVE_ALLOWLIST_ZERO_ARGUMENT',
                    'verification_status': 'SIGNATURE_CANDIDATE'
                        if parsed.get('classification') not in (
                            'UNCLASSIFIED_TYPEERROR', 'NOT_TYPEERROR')
                        else 'UNKNOWN',
                    'argument_values_used': [],
                    'traceback_locals_saved': False})
                if parsed.get('signature_candidates') or parsed.get('required_argument_count') is not None or parsed.get('argument_type_hint'):
                    parsed_count += 1
                else:
                    errors += 1
            else:
                parsed = {
                    'target': target, 'probe_status': status,
                    'classification': status,
                    'callable_type': _text(row.get('callable_type')),
                    'doc': _text(row.get('doc'))[:4000],
                    'probe_policy': 'EXPLICIT_READ_ONLY_NATIVE_ALLOWLIST_ZERO_ARGUMENT',
                    'parser_version': PARSER_VERSION,
                    'verification_status': ('UNKNOWN' if status in (
                        'MODULE_NOT_LOADED', 'NOT_EXPORTED',
                        'ZERO_ARGUMENT_CALL_SUCCEEDED') else
                        'DOC_SIGNATURE_AVAILABLE' if status == 'DOC_SIGNATURE_AVAILABLE' else 'INSPECTED'),
                    'note': 'No new signature inferred from this outcome.'}
                if status not in ('MODULE_NOT_LOADED', 'NOT_EXPORTED',
                                  'SKIPPED_NOT_NATIVE_CALLABLE',
                                  'DOC_SIGNATURE_AVAILABLE',
                                  'ZERO_ARGUMENT_CALL_SUCCEEDED'):
                    errors += 1
            try:
                if self.wotdata_store is not None:
                    self.wotdata_store.save_signature_probe(parsed)
            except Exception:
                errors += 1
                self.error_reporter.save_error(
                    'SIGNATURE_PROBE_SAVE', target, traceback.format_exc())
        self.emit(u'REPL: native signature probes finished; attempted=%d; parsed candidates=%d; unresolved/errors=%d.' % (
            attempted, parsed_count, errors))
        return {'attempted': attempted, 'parsed': parsed_count,
                'errors': errors, 'targets': len(rows)}

    def run(self):
        started = time.time()
        if self.stop_event.is_set():
            return
        else:
            self.emit(u'REPL: beginning client-side research jobs...')
            try:
                # Ignore all legacy checkpoint files. Every run starts fresh.
                self.vfs_inspected_sections = set()
                if write_research_guidance is not None:
                    try:
                        guidance_path = write_research_guidance(WOTDATA_DIR)
                        self.emit(u'REPL: research instructions prepared: %s' % to_unicode(guidance_path))
                    except Exception:
                        self.emit(u'WARNING: could not prepare research instructions: %s' % to_unicode(traceback.format_exc()[-700:]))
                self.emit(u'REPL: Phase 1-2/3 — runtime baseline and native engine API discovery; retrieving already-loaded modules...')
                self._get_runtime_environment()
                inventory = self._get_module_inventory()
                if not isinstance(inventory, dict):
                    raise ValueError('Unexpected module inventory format')
                modules = inventory.get('modules', [])
                for module_row in modules:
                    module_name = _text(module_row.get('name', ''))
                    if module_name:
                        self._progress_node('runtime.module:' + module_name,
                            module_name, 'runtime_module', 'runtime.modules',
                            'DISCOVERED', 2, {'path': _text(module_row.get('path', ''))})
                try:
                    self._save_core_discovery(modules, inventory.get('truncated', False), inventory.get('none_module_entries', 0))
                except Exception:
                    self.emit(u'WARNING: core module inventory could not be saved: %s' % to_unicode(traceback.format_exc()[-500:]))
                inventory_truncated = bool(inventory.get('truncated'))
                self.modules_seen = len(modules)
                self._save_module_inventory(modules)
                if self.wotdata_store is not None:
                    try:
                        self.wotdata_store.save_loaded_modules(modules, inventory_truncated)
                    except Exception:
                        self.emit(u'WARNING: wotdata module inventory save failed: %s' % to_unicode(traceback.format_exc()[-700:]))
                if inventory_truncated:
                    self.errors += 1
                    self.error_reporter.save_error('REPL_LIMIT', 'sys.modules', 'Loaded module inventory reached MAX_REPL_MODULES=%d.' % MAX_REPL_MODULES)
                    self.emit(u'WARNING: REPL module list limit reached (%d).' % MAX_REPL_MODULES)
                module_paths = dict(
                    (item.get('name'), _text(item.get('path', '')))
                    for item in modules if item.get('name'))
                # Deep-inspect every currently loaded module, not only names
                # matching the historical game-module prefix allowlist. This
                # includes engine systems, Python runtime modules and loaded mods.
                # Unloaded modules are not imported automatically because imports
                # may execute client code or have side effects.
                game_modules = [item.get('name') for item in modules
                                if item.get('name')]
                game_modules = sorted(set(game_modules), key=lambda name: (
                    self.CORE_MODULE_ORDER.index(name)
                    if name in self.CORE_MODULE_ORDER else len(self.CORE_MODULE_ORDER),
                    name.lower()))
                # Full Scan inspects every module already present in sys.modules.
                # No prior findings or checkpoint files are used to skip modules.
                self.emit(u'REPL: modules discovered: %d; all loaded modules scheduled for fresh deep inspection.' % len(modules))
                total_batches = (len(game_modules) + MAX_REPL_BATCH - 1) // MAX_REPL_BATCH
                for batch_index in range(total_batches):
                    if self.stop_event.is_set():
                        break
                    start = batch_index * MAX_REPL_BATCH
                    batch = game_modules[start:start + MAX_REPL_BATCH]
                    if (self.research_progress is not None and
                            not self.research_progress.can_start_layer('runtime', 2)):
                        self.emit(u'REPL: runtime layer barrier is still open; lower-level work is blocked.')
                        break
                    for module_name in batch:
                        self._progress_node('runtime.module:' + module_name,
                            module_name, 'runtime_module', 'runtime.modules',
                            'INSPECTING', 2)
                    script = self._build_module_scan_script(batch)
                    individual_errors = {}
                    individual_attempted = set()
                    try:
                        results = self._remote_exec(script)
                        if not isinstance(results, list):
                            raise ValueError('Unexpected deep-scan response')
                    except Exception:
                        self.emit(u'REPL: module batch failed; retrying one by one: %s' % to_unicode(batch))
                        results = []
                        for module_name in batch:
                            if self.stop_event.is_set():
                                break
                            individual_attempted.add(module_name)
                            try:
                                single = self._remote_exec(self._build_module_scan_script([module_name]))
                                if not isinstance(single, list):
                                    raise ValueError('Unexpected single-module response')
                                results.extend(single)
                            except Exception:
                                individual_errors[module_name] = traceback.format_exc()

                    # Ignore malformed or unexpected rows; only requested modules
                    # may be checkpointed from this response.
                    results = [
                        row for row in results
                        if isinstance(row, dict) and row.get('module') in batch
                    ]
                    received_modules = set(
                        _text(row.get('module', '')) for row in results
                        if row.get('module'))
                    missing_modules = [
                        name for name in batch if name not in received_modules
                    ]
                    retry_modules = [
                        name for name in missing_modules
                        if name not in individual_attempted
                    ]
                    if retry_modules and not self.stop_event.is_set():
                        self.emit(u'REPL: incomplete batch response; retrying %d missing modules individually.' % len(retry_modules))
                        for module_name in retry_modules:
                            if self.stop_event.is_set():
                                break
                            individual_attempted.add(module_name)
                            try:
                                single = self._remote_exec(
                                    self._build_module_scan_script([module_name]))
                                if not isinstance(single, list):
                                    raise ValueError('Unexpected single-module response')
                                results.extend([
                                    row for row in single
                                    if isinstance(row, dict) and
                                    row.get('module') == module_name
                                ])
                            except Exception:
                                individual_errors[module_name] = traceback.format_exc()

                    received_modules = set(
                        _text(row.get('module', '')) for row in results
                        if isinstance(row, dict) and row.get('module'))
                    still_missing = [
                        name for name in batch if name not in received_modules
                    ]
                    for module_name in still_missing:
                        if self.stop_event.is_set():
                            break
                        self.errors += 1
                        detail = individual_errors.get(module_name)
                        if detail:
                            category = 'REPL_MODULE_TRANSPORT'
                            message = detail
                        else:
                            category = 'REPL_MODULE_INCOMPLETE'
                            message = ('The REPL returned no module record after one '
                                       'individual retry; module may have unloaded or '
                                       'become unavailable during inspection.')
                        self.error_reporter.save_error(category, module_name, message)
                        self._progress_node('runtime.module:' + module_name,
                            module_name, 'runtime_module', 'runtime.modules',
                            'ERROR', 2, {'error': _text(message)[-500:]})

                    for item in results:
                        if self.stop_event.is_set():
                            break
                        try:
                            self._save_module_result(item)
                            module_name = item.get('module', '')
                            if module_name:
                                self._progress_node('runtime.module:' + _text(module_name),
                                    module_name, 'runtime_module', 'runtime.modules',
                                    'PARTIAL' if item.get('truncated') else 'INSPECTED',
                                    2, {'truncated': bool(item.get('truncated'))})
                            self.modules_deep_scanned += 1
                            if item.get('truncated'):
                                self.errors += 1
                                self.error_reporter.save_error('REPL_LIMIT', item.get('module', 'unknown'), 'Module reached MAX_REPL_OBJECTS_PER_MODULE=%d.' % MAX_REPL_OBJECTS_PER_MODULE)
                        except Exception:
                            self.errors += 1
                            module_name = _text(item.get('module', 'unknown'))
                            self._progress_node('runtime.module:' + module_name,
                                module_name, 'runtime_module', 'runtime.modules',
                                'ERROR', 2, {'error': _text(traceback.format_exc())[-500:]})
                            self.error_reporter.save_error('REPL_MODULE', module_name, traceback.format_exc())

                    if self.wotdata_store is not None:
                        try:
                            self.wotdata_store.flush_index()
                        except Exception:
                            self.emit(u'WARNING: wotdata index refresh failed: %s' % to_unicode(traceback.format_exc()[-700:]))
                    completed = min(start + len(batch), len(game_modules))
                    self.emit_status(u'REPL: deep inspection', u'Modules: %d / %d; objects: %d; relationships: %d; errors: %d' % (completed,
                     len(game_modules),
                     self.objects_saved,
                     self.relationships_saved,
                     self.errors), completed, len(game_modules), current_file=batch[-1] if batch else u'', elapsed=time.time() - started, workers=1, slow_count=self.errors)
                    if batch_index % 5 == 0:
                        self.emit(u'REPL: processed %d / %d modules.' % (completed, len(game_modules)))
                    if REPL_PAUSE_SECONDS > 0:
                        time.sleep(REPL_PAUSE_SECONDS)

                if not self.stop_event.is_set():
                    self._scan_structural_registries()
                if not self.stop_event.is_set():
                    if write_research_guidance is not None:
                        try:
                            guidance_path = write_research_guidance(WOTDATA_DIR)
                            self.emit(u'REPL: refreshed research instructions with saved runtime API findings: %s' % to_unicode(guidance_path))
                        except Exception:
                            self.emit(u'WARNING: could not refresh runtime-informed research instructions: %s' % to_unicode(traceback.format_exc()[-700:]))
                    self.emit(u'REPL: Core/runtime discovery stage finished; starting ResMgr directory discovery.')
                    self._run_vfs_research()
                if self.stop_event.is_set():
                    self.emit(u'REPL: inspection stopped by user.')
                else:
                    self.emit(u'REPL: inspection completed. Loaded modules: %d; inspected in detail: %d; objects: %d; relationships: %d; errors: %d.' % (self.modules_seen,
                     self.modules_deep_scanned,
                     self.objects_saved,
                     self.relationships_saved,
                     self.errors))
            except Exception:
                self.errors += 1
                self.error_reporter.save_error('REPL', 'runtime_inventory', traceback.format_exc())
                self.emit(u'REPL inspection error: %s' % to_unicode(traceback.format_exc()[-1200:]))
            return
