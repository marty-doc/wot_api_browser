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

def _safe_id(value):
    """Return a readable, collision-resistant filename component (Py 2.7)."""
    text = _text(value).replace(u'\\', u'/').strip(u'/')
    readable = []
    for char in text:
        if ((char >= u'a' and char <= u'z') or
                (char >= u'A' and char <= u'Z') or
                (char >= u'0' and char <= u'9') or char in u'._-'):
            readable.append(char)
        else:
            readable.append(u'_')
    prefix = u''.join(readable).strip(u'._-')[:72] or u'item'
    digest = hashlib.sha1(text.encode('utf-8', 'replace')).hexdigest()[:12]
    return prefix + u'_' + digest

def _json_bytes(value):
    return _text(json.dumps(value, ensure_ascii=False, sort_keys=True)).encode('utf-8', 'replace')

def _atomic_write(path, data):
    """Write beside the destination and preserve the previous file on failure."""
    parent = os.path.dirname(path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    backup_path = path + '.bak'
    # Recover a previous interrupted replacement before starting another write.
    if os.path.exists(backup_path) and not os.path.exists(path):
        os.rename(backup_path, path)
    elif os.path.exists(backup_path):
        os.remove(backup_path)
    fd, temp_path = tempfile.mkstemp(prefix='.tmp_', dir=parent)
    moved_old = False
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
            os.rename(path, backup_path)
            moved_old = True
        try:
            os.rename(temp_path, path)
        except Exception:
            if moved_old and os.path.exists(backup_path) and not os.path.exists(path):
                os.rename(backup_path, path)
                moved_old = False
            raise
        if os.path.exists(backup_path):
            os.remove(backup_path)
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
    from .research_guidance import write_research_guidance
except Exception:
    try:
        from research_guidance import write_research_guidance
    except Exception:
        write_research_guidance = None

try:
    from .vfs_inventory_worker import VFSInventoryMixin
except Exception:
    from vfs_inventory_worker import VFSInventoryMixin

class LiveScanner(VFSInventoryMixin, threading.Thread):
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
        self.wotdata_store = wotdata_store
        if self.wotdata_store is None and WotDataStore is not None:
            self.wotdata_store = WotDataStore(WOTDATA_DIR)
        self.vfs_files = set()
        self.runtime_environment = {}
        self.modules_seen = 0
        self.modules_deep_scanned = 0
        self.objects_saved = 0
        self.relationships_saved = 0
        self.errors = 0
        self.client_disconnected = False
        self.coverage_incomplete = False
        self.fatal_error = False
        self.vfs_inspected_sections = set()
        self.research_progress = research_progress
        self.phase_statuses = {'runtime_baseline': 'pending', 'native_engine': 'pending', 'component_registries': 'pending', 'vfs_inventory': 'pending'}
        self.phase_details = {}
        self.current_phase_id = ''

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

    def _write_snapshot(self, name, payload):
        directory = os.path.join(WOTDATA_DIR, '_index', 'runtime_snapshots')
        if not os.path.isdir(directory):
            os.makedirs(directory)
        path = os.path.join(directory, name)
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

    def _is_transport_failure(self, exc):
        if isinstance(exc, (socket.error, socket.timeout, EOFError)):
            return True
        message = (to_unicode(exc) + u' ' + to_unicode(getattr(self.client, 'last_error', ''))).lower()
        markers = ('closed the connection', 'disconnected', 'connection reset', 'connection aborted', 'broken pipe', 'timed out', 'transport endpoint', 'socket is closed', 'not connected', 'end of file')
        return any(marker in message for marker in markers)

    def _set_phase(self, phase_id, status, details=None):
        if phase_id not in self.phase_statuses:
            return
        self.phase_statuses[phase_id] = status
        self.phase_details[phase_id] = dict(details or {})
        if status == 'running':
            self.current_phase_id = phase_id
        elif self.current_phase_id == phase_id:
            self.current_phase_id = ''

    def _mark_batch_partial(self, module_names, reason):
        self.coverage_incomplete = True
        for module_name in module_names:
            self._progress_node('runtime.module:' + _text(module_name), module_name, 'runtime_module', 'runtime.modules', 'PARTIAL', 2, {'transport_error': _text(reason)[-500:]})

    def _remote_exec(self, script):
        command = 'exec(%r)' % script
        try:
            response = self.client.request(command)
        except Exception as exc:
            if self._is_transport_failure(exc):
                self.client_disconnected = True
                self.coverage_incomplete = True
                self.emit(u'REPL transport failure; ending this scan without retrying a disconnected session: %s' % to_unicode(exc))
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
            if self.client_disconnected:
                raise
            self.errors += 1
            self.coverage_incomplete = True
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
            'captured_at': datetime.datetime.now().strftime('%Y-%m-%dT%H:%M:%S'),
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
            module_name = to_unicode(item.get('name', ''))
            module_status = to_unicode(item.get('status', ''))
            module_path = to_unicode(item.get('path', ''))
            path_suffix = (u'; path: ' + module_path) if module_path else u''
            lines.append(u'- **%s** — %s%s' % (
                module_name, module_status, path_suffix))
        lines.extend([u'', u'## Python runtime modules', u''])
        for item in runtime_rows:
            module_name = to_unicode(item.get('name', ''))
            module_status = to_unicode(item.get('status', ''))
            module_path = to_unicode(item.get('path', ''))
            path_suffix = (u'; path: ' + module_path) if module_path else u''
            lines.append(u'- **%s** — %s%s' % (
                module_name, module_status, path_suffix))
        lines.append('')
        _atomic_write(md_path, ('\n'.join(lines)).encode('utf-8'))
        self._write_snapshot('core_discovery.json', payload)
        return json_path

    def _build_module_scan_script(self, module_names):
        script = r'''
import sys, types, json
_names = %s
_max_objects = %d
_sensitive = %s
_output = []

def _safe_text(value, limit):
    try:
        if value is None:
            return ""
        if isinstance(value, unicode):
            result = value
        else:
            result = unicode(value, "utf-8", "replace")
        return result[:limit]
    except Exception:
        try:
            return str(value)[:limit]
        except Exception:
            return "<unavailable>"

def _type_name(value):
    try:
        cls = type(value)
        module_name = getattr(cls, "__module__", "") or ""
        name = getattr(cls, "__name__", "") or str(cls)
        return _safe_text(module_name + "." + name, 300)
    except Exception:
        return "unknown"

def _safe_doc(value):
    try:
        return _safe_text(getattr(value, "__doc__", "") or "", 2000)
    except Exception:
        return ""

def _safe_signature(value):
    try:
        target = getattr(value, "im_func", value)
        code = getattr(target, "func_code", None)
        if code is None:
            code = getattr(target, "__code__", None)
        if code is None:
            return ""
        names = list(code.co_varnames[:code.co_argcount])
        flags = code.co_flags
        pos = code.co_argcount
        if flags & 4 and len(code.co_varnames) > pos:
            names.append("*" + code.co_varnames[pos])
            pos += 1
        if flags & 8 and len(code.co_varnames) > pos:
            names.append("**" + code.co_varnames[pos])
        defaults = getattr(target, "func_defaults", None)
        if defaults:
            count = min(len(defaults), len(names))
            start = len(names) - count
            for index in range(start, len(names)):
                names[index] += "=" + _safe_text(defaults[index], 80)
        return "(" + ", ".join(names) + ")"
    except Exception:
        return ""

def _safe_signature_details(value):
    """Read Python code metadata; never invoke the callable."""
    try:
        target = getattr(value, "im_func", value)
        code = getattr(target, "func_code", None)
        if code is None:
            code = getattr(target, "__code__", None)
        if code is None:
            return {"kind": "native_callable",
                    "callable_type": _type_name(value),
                    "doc_signature": _safe_doc(value)}
        defaults = getattr(target, "func_defaults", None)
        if defaults is None:
            defaults = getattr(target, "__defaults__", None)
        safe_defaults = []
        for default in list(defaults or ()):
            if default is None or isinstance(default, (bool, int, float, str, unicode)):
                safe_defaults.append(_safe_text(default, 80))
            else:
                safe_defaults.append("<default:" + _type_name(default) + ">")
        result = {
            "kind": "python_code_object",
            "arg_count": int(code.co_argcount),
            "argument_names": list(code.co_varnames[:code.co_argcount]),
            "defaults": safe_defaults,
            "varargs": bool(code.co_flags & 4),
            "varkw": bool(code.co_flags & 8),
            "filename": _safe_text(getattr(code, "co_filename", ""), 1000),
            "first_line": int(getattr(code, "co_firstlineno", 0) or 0),
            "code_flags": int(code.co_flags)
        }
        kwonly = getattr(code, "co_kwonlyargcount", None)
        if kwonly is not None:
            result["kwonly_arg_count"] = int(kwonly)
        return result
    except Exception:
        return {"kind": "signature_metadata_unavailable"}

def _add(rows, qualified, name, kind, module_name, doc="", signature="",
         repr_text="", attributes=None):
    if _max_objects and len(rows) >= _max_objects:
        return
    rows.append({
        "qualified_name": _safe_text(qualified, 1000),
        "name": _safe_text(name, 300),
        "kind": kind,
        "module": _safe_text(module_name, 500),
        "doc": _safe_text(doc, 2000),
        "signature": _safe_text(signature, 1000),
        "repr_text": _safe_text(repr_text, 500),
        "attributes": attributes or {},
        "source": "REPL",
        "status": "INSPECTED",
        "verification_status": "INSPECTED",
        "evidence_type": "RUNTIME_INTROSPECTION"
    })

def _is_class(value):
    try:
        return isinstance(value, type) or isinstance(value, types.ClassType)
    except Exception:
        return isinstance(value, type)

def _is_function(value):
    allowed = [
        types.FunctionType, types.BuiltinFunctionType,
        types.BuiltinMethodType
    ]
    try:
        allowed.append(types.MethodType)
    except Exception:
        pass
    try:
        allowed.append(types.UnboundMethodType)
    except Exception:
        pass
    try:
        return isinstance(value, tuple(allowed))
    except Exception:
        return False

def _is_sensitive(name):
    lower = _safe_text(name, 300).lower()
    return any(part in lower for part in _sensitive)

_forbidden_objects = set()
_bw_module = sys.modules.get("BigWorld")
if _bw_module is not None:
    try:
        _bw_namespace = vars(_bw_module)
        for _forbidden_name in ("quit", "restartGame", "disconnect", "resetEntityManager", "clearAllSpaces"):
            if _forbidden_name in _bw_namespace:
                _forbidden_objects.add(id(_bw_namespace[_forbidden_name]))
    except Exception:
        pass

def _is_forbidden_bigworld_value(module_name, name, value):
    forbidden = ("quit", "restartgame", "disconnect", "resetentitymanager", "clearallspaces")
    if module_name == "BigWorld" and _safe_text(name, 300).lower() in forbidden:
        return True
    if id(value) in _forbidden_objects:
        return True
    if not _is_function(value):
        return False
    try:
        origin = _safe_text(getattr(value, "__module__", "") or "", 100).lower()
        target = _safe_text(getattr(value, "__name__", "") or "", 100).lower()
        return origin == "bigworld" and target in forbidden
    except Exception:
        return False

for _module_name in _names:
    _module = sys.modules.get(_module_name)
    if _module is None:
        continue
    try:
        _namespace = vars(_module)
    except Exception:
        _namespace = {}
    _rows = []
    _rels = []
    _module_path = _safe_text(_namespace.get("__file__", ""), 1000)
    _module_doc = _safe_doc(_module)
    _module_attr_names = [
        str(key) for key, value in _namespace.items()
        if (not str(key).startswith("__") and
            not _is_forbidden_bigworld_value(_module_name, key, value))
    ]
    _module_attrs = sorted(_module_attr_names)[:300]
    _add(
        _rows, _module_name, _module_name, "module",
        _module_name, _module_doc, "",
        _module_path,
        {"attribute_names": _module_attrs,
         "attribute_count": len(_module_attr_names)}
    )

    for _key, _value in list(_namespace.items()):
        _key_text = _safe_text(_key, 300)
        if _is_forbidden_bigworld_value(_module_name, _key, _value):
            continue
        if _key_text.startswith("__") or _key == "__builtins__":
            continue
        _qualified = _module_name + "." + _key_text
        if (_is_sensitive(_key) and
                not isinstance(_value, types.ModuleType) and
                not _is_class(_value) and not _is_function(_value)):
            _add(_rows, _qualified, _key_text, "redacted_sensitive",
                 _module_name, "", "", "",
                 {"value_collected": False, "value_type": _type_name(_value)})
            continue
        if isinstance(_value, types.ModuleType):
            _target = _safe_text(getattr(_value, "__name__", _key), 500)
            _rels.append({
                "source_name": _module_name,
                "target_name": _target,
                "relation_type": "IMPORTS",
                "evidence": "Runtime module namespace reference",
                "source_file": "REPL",
                "line_number": 0
            })
            continue

        if _is_class(_value):
            _bases = []
            try:
                for _base in getattr(_value, "__bases__", ()):
                    _base_name = getattr(_base, "__module__", "") + "." + \
                                 getattr(_base, "__name__", str(_base))
                    _bases.append(_safe_text(_base_name, 500))
                    _rels.append({
                        "source_name": _qualified,
                        "target_name": _base_name,
                        "relation_type": "INHERITS",
                        "evidence": "Runtime class __bases__",
                        "source_file": "REPL",
                        "line_number": 0
                    })
            except Exception:
                pass
            try:
                _class_dict = vars(_value)
            except Exception:
                _class_dict = {}
            _class_attr_names = [
                str(key) for key, value in _class_dict.items()
                if (not str(key).startswith("__") and
                    not _is_forbidden_bigworld_value(_module_name, key, value))
            ]
            _class_attrs = sorted(_class_attr_names)[:300]
            _add(
                _rows, _qualified, _key, "class",
                _module_name, _safe_doc(_value), "",
                "", {"bases": _bases, "attribute_names": _class_attrs,
                     "attribute_count": len(_class_attr_names)}
            )

            for _member_name, _member in list(_class_dict.items()):
                if _is_forbidden_bigworld_value(_module_name, _member_name, _member):
                    continue
                if str(_member_name).startswith("__"):
                    continue
                if isinstance(_member, staticmethod) or isinstance(_member, classmethod):
                    try:
                        _member = _member.__get__(None, _value)
                    except Exception:
                        continue
                _member_qname = _qualified + "." + str(_member_name)
                if _is_function(_member):
                    _add(
                        _rows, _member_qname, _member_name, "method",
                        _module_name, _safe_doc(_member),
                        _safe_signature(_member), "",
                        {"owner_class": _qualified, "signature_details": _safe_signature_details(_member)}
                    )
                    _rels.append({
                        "source_name": _qualified,
                        "target_name": _member_qname,
                        "relation_type": "DECLARES_METHOD",
                        "evidence": "Runtime class dictionary",
                        "source_file": "REPL",
                        "line_number": 0
                    })
                elif isinstance(_member, property):
                    _add(
                        _rows, _member_qname, _member_name, "property",
                        _module_name, _safe_doc(_member), "", "",
                        {"owner_class": _qualified,
                         "has_getter": bool(_member.fget),
                         "has_setter": bool(_member.fset),
                         "has_deleter": bool(_member.fdel)}
                    )
                    _rels.append({
                        "source_name": _qualified,
                        "target_name": _member_qname,
                        "relation_type": "DECLARES_PROPERTY",
                        "evidence": "Runtime property descriptor",
                        "source_file": "REPL",
                        "line_number": 0
                    })
            continue

        if _is_function(_value):
            _add(
                _rows, _qualified, _key, "function",
                _module_name, _safe_doc(_value),
                _safe_signature(_value), "",
                {"callable": True, "signature_details": _safe_signature_details(_value)}
            )
            continue

        if isinstance(_value, (str, int, float, bool, type(None))):
            _simple_repr = _safe_text(_value, 200)
            _add(
                _rows, _qualified, _key, "constant",
                _module_name, "", "", _simple_repr,
                {"value_type": _type_name(_value)}
            )
            continue

        # Inspect only an already-present module global instance. Do not
        # invoke properties, methods, descriptors or custom repr functions.
        _value_type = _type_name(_value)
        if _value_type.startswith(("builtins.", "__builtin__.", "exceptions.")):
            continue
        try:
            _instance_dict = object.__getattribute__(_value, "__dict__")
        except Exception:
            _instance_dict = None
        if isinstance(_instance_dict, dict):
            _instance_attr_names = []
            for _attr_name, _attr_value in list(_instance_dict.items()):
                if _is_sensitive(_attr_name):
                    continue
                _instance_attr_names.append({
                    "name": _safe_text(_attr_name, 200),
                    "type": _type_name(_attr_value)
                })
                if len(_instance_attr_names) >= 100:
                    break
            _add(
                _rows, _qualified, _key, "runtime_instance",
                _module_name, "", "", "",
                {"class": _value_type,
                 "attribute_names": _instance_attr_names,
                 "attribute_count": len(_instance_dict)}
            )
            _rels.append({
                "source_name": _module_name,
                "target_name": _value_type,
                "relation_type": "EXPOSES_RUNTIME_INSTANCE",
                "evidence": "Instance found in module global namespace",
                "source_file": "REPL",
                "line_number": 0
            })

    # Full Scan is structural: no discovered runtime callable is invoked.

_output.append({
        "module": _module_name,
        "path": _module_path,
        "objects": _rows,
        "relationships": _rels,
        "truncated": bool(_max_objects and len(_rows) >= _max_objects)
    })

print(json.dumps(_output, ensure_ascii=True))
''' % (json.dumps(module_names), int(MAX_REPL_OBJECTS_PER_MODULE), repr(list(self.SENSITIVE_NAME_PARTS)))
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
        _queue = [(_root, "", "", 0)]
        _cursor = 0
        while _cursor < len(_queue):
            _section, _parent_path, _parent_index_path, _depth = _queue[_cursor]
            _cursor += 1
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
            _queue.extend(_children)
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
                error_text = traceback.format_exc()
                # A lost REPL transport invalidates the rest of this live scan.
                # Do not disguise it as an ordinary per-registry parse failure.
                if self.client_disconnected:
                    raise
                result = {'path': registry_path, 'nodes': [],
                          'status': 'FAILED',
                          'error': to_unicode(error_text[-1000:])}
            json_path = os.path.join(directory, _safe_id(registry_path) + '.json')
            _atomic_write(json_path, _json_bytes(result))
            nodes = result.get('nodes', []) or []
            registry_status = result.get('status', 'UNKNOWN')
            progress_status = ('INSPECTED' if registry_status == 'ENUMERATED'
                               else 'PARTIAL' if registry_status == 'PARTIAL'
                               else 'ERROR')
            self._progress_node(
                'contract.registry:' + registry_path, registry_path,
                'structural_registry', 'architecture.registries',
                progress_status, 0,
                {'dispatch_scope': 'contracts', 'dispatch_level': 0,
                 'node_count': len(nodes),
                 'error': _text(result.get('error', ''))[:500]})
            if registry_status != 'ENUMERATED':
                self.errors += 1
                self.coverage_incomplete = True
                self.error_reporter.save_error(
                    'STRUCTURAL_REGISTRY', registry_path,
                    result.get('error') or registry_status)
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

    def run_level(self, level):
        """Run one explicitly selected research level without the other levels."""
        started = time.time()
        level = int(level)
        names = {1: 'WorldOfTanks.exe',
                 2: 'Native Engine - C++ / BigWorld Core',
                 3: 'Embedded Python Runtime',
                 4: 'Python Client',
                 5: 'Data / Resources'}
        if level not in names:
            raise ValueError('Unknown scan level: %s' % level)
        result = {'level': level, 'name': names[level], 'status': 'running',
                  'started_at': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
                  'modules_discovered': 0, 'modules_inspected': 0,
                  'vfs_files': 0, 'errors': 0}
        self.emit(u'SCAN LVL%d: %s — starting.' % (level, to_unicode(names[level])))
        try:
            if level == 1:
                self._get_runtime_environment()
                if not self.runtime_environment:
                    raise RuntimeError('Runtime metadata was not returned by REPL.')
                self._write_snapshot('scan_level_1_executable.json', {
                    'schema_version': 1, 'level': 1,
                    'captured_at': result['started_at'],
                    'evidence_source': 'live_REPL_sys_and_os_metadata',
                    'executable_reported_by_python': self.runtime_environment.get('executable', ''),
                    'process_id': self.runtime_environment.get('process_id'),
                    'python_version': self.runtime_environment.get('python_version', ''),
                    'platform': self.runtime_environment.get('platform', ''),
                    'working_directory': self.runtime_environment.get('current_working_directory', ''),
                    'bigworld_version_constants': self.runtime_environment.get('bigworld_version_constants', {}),
                    'limitations': ['sys.executable is reported by embedded Python, not an independent Windows process-image query.',
                                    'The executable binary is not opened or parsed.']})
            elif level == 5:
                if write_research_guidance is not None:
                    write_research_guidance(WOTDATA_DIR)
                # A standalone lvl5 pass starts at the VFS roots. Do not let
                # stale per-depth ledger entries from an earlier interrupted run
                # block this independent discovery pass.
                previous_progress = self.research_progress
                self.research_progress = None
                try:
                    vfs_status = self._run_vfs_research()
                finally:
                    self.research_progress = previous_progress
                result['vfs_files'] = len(self.vfs_files)
                if vfs_status not in ('complete', 'complete_with_errors'):
                    result['status'] = 'incomplete'
                elif vfs_status == 'complete_with_errors':
                    result['status'] = 'complete_with_errors'
            else:
                inventory = self._get_module_inventory()
                if not isinstance(inventory, dict):
                    raise ValueError('Unexpected loaded-module inventory response.')
                runtime_names = set((
                    '__builtin__', 'builtins', 'exceptions', 'sys', 'types',
                    'gc', 'inspect', 'dis', 'opcode', 'operator', 'collections',
                    'weakref', 'copy', 'copy_reg', 'math', 'cmath', 'struct',
                    'itertools', 'functools', 'thread', 'threading', 'Queue',
                    'queue', 'marshal', 'imp', 'new', 'array', 'StringIO',
                    'cStringIO', 'time', 'datetime', 'calendar', 'locale',
                    're', 'sre', 'sre_compile', 'sre_parse', 'string', 'os',
                    'nt', 'posix', 'ntpath', 'posixpath', 'stat', 'shutil',
                    'tempfile', 'glob', 'fnmatch', 'io', 'codecs', 'encodings',
                    'json', 'simplejson', 'logging', 'traceback', 'warnings',
                    'linecache', 'token', 'tokenize', 'platform', 'errno',
                    'socket', 'select', 'ssl', 'urlparse', 'urllib', 'urllib2',
                    'httplib', 'hashlib', 'md5', 'sha', 'hmac', 'random',
                    'zlib', 'gzip', 'zipfile', 'tarfile', 'binascii',
                    'pickle', 'cPickle', 'zipimport', 'pkgutil', 'site',
                    'sitecustomize', 'UserDict', 'UserList', 'UserString',
                    'xml', 'email', 'csv', 'ConfigParser', 'subprocess',
                    'multiprocessing', 'platform', 'sysconfig', 'errno'))
                native_names = set(('BigWorld', 'ResMgr', 'Math', 'GUI', 'Keys', 'Physics', 'SoundGroups', 'PlayerEvents'))
                modules = inventory.get('modules', [])
                result['inventory_truncated'] = bool(inventory.get('truncated'))
                if inventory.get('truncated'):
                    self.coverage_incomplete = True
                    self.errors += 1
                    truncation_message = (
                        'sys.modules inventory was truncated before all loaded '
                        'modules could be classified; this level cannot be '
                        'reported as a complete scan.')
                    self.error_reporter.save_error(
                        'REPL_LIMIT', 'sys.modules', truncation_message)
                    self.emit(u'SCAN LVL%d WARNING: loaded-module inventory was truncated; results are incomplete.' % level)
                if level == 2:
                    selected = [row for row in modules if row.get('name') in native_names]
                elif level == 3:
                    selected = [row for row in modules
                                if row.get('name') in runtime_names
                                and row.get('name') not in native_names]
                else:
                    selected = [row for row in modules
                                if row.get('game')
                                and row.get('name') not in native_names
                                and row.get('name') not in runtime_names]
                selected.sort(key=lambda row: _text(row.get('name')).lower())
                if level == 2:
                    loaded_native = set(row.get('name') for row in selected)
                    result['expected_native_modules'] = [
                        {'name': name,
                         'status': ('LOADED' if name in loaded_native else
                                    'UNKNOWN_INCOMPLETE_INVENTORY'
                                    if inventory.get('truncated') else
                                    'NOT_LOADED_AT_SCAN')}
                        for name in sorted(native_names)]
                    if not selected:
                        self.coverage_incomplete = True
                        result['note'] = (
                            'No allowlisted native engine module appeared in '
                            'sys.modules. This is NOT proof that native engine '
                            'APIs are absent; their bindings may be exposed '
                            'through another mechanism or loaded lazily.')
                result['modules_discovered'] = len(selected)
                if level in (3, 4) and not selected:
                    self.coverage_incomplete = True
                    self.errors += 1
                    empty_message = (
                        'No loaded modules matched the expected classification '
                        'for this level. This is a coverage gap, not proof that '
                        'the runtime or client layer is absent.')
                    result['note'] = empty_message
                    self.error_reporter.save_error(
                        'LEVEL%d_EMPTY_INVENTORY' % level,
                        'sys.modules', empty_message)
                    self.emit(u'SCAN LVL%d WARNING: no matching modules were discovered; marking this level incomplete.' % level)
                self.modules_seen = len(selected)
                self._save_module_inventory(selected)
                self._write_snapshot('scan_level_%d_module_inventory.json' % level, {
                    'schema_version': 1, 'level': level,
                    'captured_at': result['started_at'],
                    'inventory_truncated': bool(inventory.get('truncated')),
                    'modules': selected,
                    'classification_note': (
                        'Level 2 is an explicit native BigWorld module allowlist; '
                        'level 3 uses modules not classified as game modules; '
                        'level 4 uses game/client modules. Classification is '
                        'based on observed module names and paths, not a claim '
                        'that every module was loaded.')})
                for index, row in enumerate(selected):
                    if self.stop_event.is_set() or self.client_disconnected:
                        break
                    module_name = _text(row.get('name', ''))
                    if not module_name:
                        continue
                    self._progress_node('runtime.module:' + module_name, module_name,
                        'runtime_module', 'runtime.modules', 'INSPECTING', 2,
                        {'scan_level': level})
                    try:
                        rows = self._remote_exec(self._build_module_scan_script([module_name]))
                        if not isinstance(rows, list) or not rows or rows[0].get('module') != module_name:
                            raise ValueError('Missing or mismatched module inspection result.')
                        item = rows[0]
                        self._save_module_result(item)
                        self.modules_deep_scanned += 1
                        result['modules_inspected'] += 1
                        self._progress_node('runtime.module:' + module_name, module_name,
                            'runtime_module', 'runtime.modules', 'INSPECTED', 2,
                            {'scan_level': level, 'object_count': len(item.get('objects', []))})
                    except Exception as exc:
                        if self.client_disconnected:
                            raise
                        self.errors += 1
                        self.coverage_incomplete = True
                        self._progress_node('runtime.module:' + module_name, module_name,
                            'runtime_module', 'runtime.modules', 'ERROR', 2,
                            {'scan_level': level, 'error': _text(exc)[:500]})
                        self.error_reporter.save_error('LEVEL%d_MODULE' % level,
                            module_name, traceback.format_exc())
                    if index % 10 == 0:
                        self.emit_status(u'Scan lvl%d — %s' % (level, to_unicode(names[level])),
                            u'Modules: %d / %d; inspected: %d; errors: %d' % (
                                index + 1, len(selected), result['modules_inspected'], self.errors),
                            index + 1, len(selected), module_name,
                            time.time() - started, 1, self.errors)
                if level == 4 and not self.stop_event.is_set() and not self.client_disconnected:
                    self._scan_structural_registries()
            if self.stop_event.is_set():
                result['status'] = 'stopped'
            elif self.client_disconnected:
                result['status'] = 'incomplete'
            elif self.fatal_error:
                result['status'] = 'failed'
            elif self.coverage_incomplete:
                result['status'] = 'incomplete'
            elif self.errors and result['status'] == 'running':
                result['status'] = 'complete_with_errors'
            elif result['status'] == 'running':
                result['status'] = 'complete'
        except Exception:
            result['status'] = 'incomplete' if self.client_disconnected else 'failed'
            result['error'] = _text(traceback.format_exc())[-4000:]
            self.fatal_error = not self.client_disconnected
            self.emit(u'SCAN LVL%d ERROR: %s' % (level, to_unicode(result['error'][-1200:])))
        result.update({
            'finished_at': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ'),
            'elapsed_seconds': round(time.time() - started, 2),
            'modules_discovered': result.get('modules_discovered', self.modules_seen),
            'modules_inspected': result.get('modules_inspected', self.modules_deep_scanned),
            'vfs_files': result.get('vfs_files', len(self.vfs_files)),
            'errors': self.errors,
            'client_disconnected': bool(self.client_disconnected)})
        self._write_snapshot('scan_level_%d_status.json' % level, result)
        if self.wotdata_store is not None:
            try:
                self.wotdata_store.flush_index()
                self.wotdata_store.finalize_research_graph()
            except Exception:
                self.emit(u'WARNING: knowledge index finalization failed for scan lvl%d.' % level)
        self.emit(u'SCAN LVL%d finished: status=%s; modules=%d; inspected=%d; errors=%d.' % (
            level, to_unicode(result['status']), result['modules_discovered'],
            result['modules_inspected'], result['errors']))
        return result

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
                self._set_phase('runtime_baseline', 'running')
                baseline_errors = self.errors
                self.emit(u'REPL: Phase 1 — capturing process/runtime metadata and loaded-module inventory...')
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
                    self.errors += 1
                    self.coverage_incomplete = True
                    self.error_reporter.save_error('CORE_MODULE_INVENTORY_SAVE', 'sys.modules', traceback.format_exc())
                    self.emit(u'WARNING: core module inventory could not be saved: %s' % to_unicode(traceback.format_exc()[-500:]))
                inventory_truncated = bool(inventory.get('truncated'))
                self.modules_seen = len(modules)
                self._save_module_inventory(modules)
                if self.wotdata_store is not None:
                    try:
                        self.wotdata_store.save_loaded_modules(modules, inventory_truncated)
                    except Exception:
                        self.errors += 1
                        self.coverage_incomplete = True
                        self.error_reporter.save_error('LOADED_MODULE_INVENTORY_SAVE', 'sys.modules', traceback.format_exc())
                        self.emit(u'WARNING: wotdata module inventory save failed: %s' % to_unicode(traceback.format_exc()[-700:]))
                self._set_phase('runtime_baseline', 'complete_with_errors' if self.errors > baseline_errors else 'complete', {'loaded_modules': len(modules), 'none_module_entries': int(inventory.get('none_module_entries', 0) or 0), 'truncated': bool(inventory.get('truncated')), 'errors': self.errors - baseline_errors})
                self._set_phase('native_engine', 'running')
                native_errors = self.errors
                if inventory_truncated:
                    self.coverage_incomplete = True
                    self.errors += 1
                    self._set_phase('runtime_baseline', 'complete_with_errors', {
                        'loaded_modules': len(modules),
                        'truncated': True,
                        'errors': self.errors - baseline_errors})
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
                # No prior findings or saved state are used to skip modules.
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
                        self.coverage_incomplete = True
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
                    except Exception as batch_exc:
                        if self.client_disconnected:
                            self._mark_batch_partial(batch, batch_exc)
                            raise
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
                            except Exception as individual_exc:
                                if self.client_disconnected:
                                    self._mark_batch_partial(batch, individual_exc)
                                    raise
                                individual_errors[module_name] = traceback.format_exc()

                    # Ignore malformed or unexpected rows; only requested modules
                    # may be recorded from this response.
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
                            except Exception as individual_exc:
                                if self.client_disconnected:
                                    self._mark_batch_partial(batch, individual_exc)
                                    raise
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
                        self.coverage_incomplete = True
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
                                self.coverage_incomplete = True
                                self.errors += 1
                                self.error_reporter.save_error('REPL_LIMIT', item.get('module', 'unknown'), 'Module reached MAX_REPL_OBJECTS_PER_MODULE=%d.' % MAX_REPL_OBJECTS_PER_MODULE)
                        except Exception:
                            self.errors += 1
                            self.coverage_incomplete = True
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

                if self.stop_event.is_set():
                    self._set_phase('native_engine', 'partial', {'loaded_modules': self.modules_seen, 'inspected_modules': self.modules_deep_scanned})
                elif self.client_disconnected:
                    self._set_phase('native_engine', 'partial', {'loaded_modules': self.modules_seen, 'inspected_modules': self.modules_deep_scanned, 'reason': 'REPL disconnected'})
                else:
                    self._set_phase('native_engine', 'complete_with_errors' if self.errors > native_errors else 'complete', {'loaded_modules': self.modules_seen, 'inspected_modules': self.modules_deep_scanned, 'errors': self.errors - native_errors})

                if not self.stop_event.is_set():
                    self._set_phase('component_registries', 'running')
                    registry_errors = self.errors
                    self._scan_structural_registries()
                    if not self.stop_event.is_set() and not self.client_disconnected:
                        self._set_phase('component_registries', 'complete_with_errors' if self.errors > registry_errors else 'complete', {'registries': 2, 'errors': self.errors - registry_errors})
                if not self.stop_event.is_set() and not self.client_disconnected:
                    if write_research_guidance is not None:
                        try:
                            guidance_path = write_research_guidance(WOTDATA_DIR)
                            self.emit(u'REPL: refreshed research instructions with saved runtime API findings: %s' % to_unicode(guidance_path))
                        except Exception:
                            self.emit(u'WARNING: could not refresh runtime-informed research instructions: %s' % to_unicode(traceback.format_exc()[-700:]))
                    self.emit(u'REPL: Core/runtime discovery stage finished; starting ResMgr directory discovery.')
                    self._set_phase('vfs_inventory', 'running')
                    vfs_status = self._run_vfs_research()
                    self._set_phase('vfs_inventory', vfs_status, {'vfs_files': len(self.vfs_files), 'errors': self.errors})
                if self.stop_event.is_set():
                    self.emit(u'REPL: inspection stopped by user.')
                else:
                    self.emit(u'REPL: inspection completed. Loaded modules: %d; inspected in detail: %d; objects: %d; relationships: %d; errors: %d.' % (self.modules_seen,
                     self.modules_deep_scanned,
                     self.objects_saved,
                     self.relationships_saved,
                     self.errors))
            except Exception:
                error_text = traceback.format_exc()
                self.errors += 1
                self.fatal_error = not self.client_disconnected
                if self.client_disconnected:
                    self.coverage_incomplete = True
                # Emit and preserve the original failure before attempting
                # diagnostics. Error reporting must never replace the real cause.
                self.emit(u'REPL inspection error: %s' % to_unicode(error_text[-1800:]))
                try:
                    self.error_reporter.save_error(
                        'REPL', 'runtime_inventory', error_text)
                except Exception:
                    self.emit(u'REPL diagnostic save also failed: %s' %
                              to_unicode(traceback.format_exc()[-900:]))
                if self.current_phase_id:
                    phase_status = 'partial' if self.stop_event.is_set() or self.client_disconnected else 'failed'
                    try:
                        self._set_phase(self.current_phase_id, phase_status, {'error': _text(error_text)[-1500:]})
                    except Exception:
                        self.emit(u'WARNING: could not persist failed phase status.')
                for phase_id, status in list(self.phase_statuses.items()):
                    if status == 'pending':
                        try:
                            self._set_phase(phase_id, 'blocked', {'reason': 'An earlier Full Scan phase did not finish.'})
                        except Exception:
                            pass
            if self.stop_event.is_set() or self.client_disconnected:
                if self.current_phase_id and self.phase_statuses.get(
                        self.current_phase_id) == 'running':
                    self._set_phase(self.current_phase_id, 'partial', {
                        'reason': 'Scan stopped or REPL disconnected.'})
                for phase_id, status in list(self.phase_statuses.items()):
                    if status == 'pending':
                        self._set_phase(phase_id, 'blocked', {'reason': 'Scan stopped or REPL disconnected before this phase started.'})
            return
