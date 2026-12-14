# -*- coding: utf-8 -*-
from __future__ import print_function
import os
import sys
import re
import json
import time
import hashlib
import socket
import tempfile
import threading
import traceback
import datetime
import subprocess
import shutil
try:
    import Queue
except ImportError:
    import queue as Queue

from include.repl_client import REPLClient
from include.research_exclusions import is_excluded_vfs_path
try:
    from include.research_graph import ResearchGraph
    RESEARCH_GRAPH_IMPORT_ERROR = ''
except Exception:
    ResearchGraph = None
    RESEARCH_GRAPH_IMPORT_ERROR = traceback.format_exc()

try:
    from include.research_plan import initialize_plan as initialize_research_plan
    from include.research_plan import update_phase as update_research_phase
except Exception:
    initialize_research_plan = None
    update_research_phase = None
try:
    from include.research_progress import ResearchProgress
except Exception:
    ResearchProgress = None

try:
    from include.research_guidance import write_research_guidance
except Exception:
    write_research_guidance = None

try:
    import Tkinter as tk
    import ttk
    import tkFileDialog
    import tkMessageBox
except ImportError:
    import tkinter as tk
    from tkinter import ttk
    from tkinter import filedialog as tkFileDialog
    from tkinter import messagebox as tkMessageBox


def _text(value):
    """Convert arbitrary values to Unicode safely on Python 2.7 and Python 3."""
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


def _safe_id(value):
    return hashlib.sha1(_text(value).encode('utf-8', 'replace')).hexdigest()


def _path_is_within(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _is_excluded_vfs_path(path):
    """Return True only for the client-root mods/res_mods trees."""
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

        backup = path + '.old'
        if os.path.exists(backup):
            if not os.path.exists(path):
                os.rename(backup, path)
            else:
                os.remove(backup)
        if os.path.exists(path):
            os.rename(path, backup)
        try:
            os.rename(temp_path, path)
            if os.path.exists(backup):
                os.remove(backup)
        except Exception:
            if os.path.exists(backup) and not os.path.exists(path):
                os.rename(backup, path)
            raise

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


class RuntimeCheckpointStore(object):
    """Small JSON-only checkpoint store; it contains no research payload shards."""

    def __init__(self, root):
        self.root = root
        self.system_root = os.path.join(root, '_system')
        self.checkpoint_root = os.path.join(self.system_root, 'checkpoints')
        if not os.path.isdir(self.checkpoint_root):
            os.makedirs(self.checkpoint_root)
        self.checkpoint_path = os.path.join(self.checkpoint_root, 'scan_state.json')
        self.manifest_path = os.path.join(self.system_root, 'status.json')

    def write_checkpoint(self, state):
        payload = dict(state or {})
        payload['updated_utc'] = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
        _atomic_write(self.checkpoint_path, _json_bytes(payload))

    def flush(self, status='ready', extra=None):
        payload = {'status': status, 'updated_utc': datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')}
        if extra:
            payload.update(extra)
        _atomic_write(self.manifest_path, _json_bytes(payload))


class KnowledgeErrorReporter(object):
    """Persist research diagnostics as structured JSON/Markdown knowledge."""

    def __init__(self, wotdata_store=None):
        self.wotdata_store = wotdata_store

    def save_error(self, category, target, error):
        if self.wotdata_store is not None:
            return self.wotdata_store.save_error_record(category, target, error)
        log_message(u'%s: %s: %s' % (category, target, error))


APP_TITLE = 'WoT Client Research Browser'
DEFAULT_HOST = '127.0.0.1'
DEFAULT_PORT = 2222
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WOTDATA_DIR = os.path.join(BASE_DIR, 'wotdata')
DATA_DIR = os.path.join(WOTDATA_DIR, '_system')
TEMP_DIR = os.path.join(BASE_DIR, 'temp')
RES_DIR = os.path.join(BASE_DIR, 'res')
PACKAGE_INDEX_PATH = os.path.join(DATA_DIR, 'packages_index.json')
CLIENT_MAP_DIR = os.path.join(DATA_DIR, 'client_maps')
_INCLUDE_DIR = os.path.join(BASE_DIR, 'include')
if _INCLUDE_DIR not in sys.path:
    sys.path.insert(0, _INCLUDE_DIR)
try:
    from wotdata_store import WotDataStore
    WOTDATA_IMPORT_ERROR = ''
except Exception:
    WotDataStore = None
    WOTDATA_IMPORT_ERROR = traceback.format_exc()
try:
    from pkg_scanner import scan_packages
    PKG_SCANNER_IMPORT_ERROR = ''
except Exception:
    scan_packages = None
    PKG_SCANNER_IMPORT_ERROR = traceback.format_exc()
try:
    from client_map_worker import (
        scan_client, build_file_type_catalog, build_resource_tree)
    CLIENT_MAP_IMPORT_ERROR = ''
except Exception:
    scan_client = None
    build_file_type_catalog = None
    build_resource_tree = None
    CLIENT_MAP_IMPORT_ERROR = traceback.format_exc()
try:
    from resource_map_viewer import open_resource_map
    RESOURCE_MAP_VIEWER_IMPORT_ERROR = ''
except Exception:
    open_resource_map = None
    RESOURCE_MAP_VIEWER_IMPORT_ERROR = traceback.format_exc()
try:
    from resource_pipeline import run_resource_pipeline
    RESOURCE_PIPELINE_IMPORT_ERROR = ''
except Exception:
    run_resource_pipeline = None
    RESOURCE_PIPELINE_IMPORT_ERROR = traceback.format_exc()
try:
    from static_script_worker import scan_static_scripts
    STATIC_SCRIPT_IMPORT_ERROR = ''
except Exception:
    scan_static_scripts = None
    STATIC_SCRIPT_IMPORT_ERROR = traceback.format_exc()
try:
    from decompile_tool import DecompileToolWindow
    DECOMPILE_TOOL_IMPORT_ERROR = ''
except Exception:
    DecompileToolWindow = None
    DECOMPILE_TOOL_IMPORT_ERROR = traceback.format_exc()
CONFIG_DIR = os.path.join(DATA_DIR, 'config')
LOG_DIR = os.path.join(DATA_DIR, 'logs')
SETTINGS_PATH = os.path.join(CONFIG_DIR, 'settings.json')
LOG_PATH = os.path.join(LOG_DIR, 'application.log')
CONNECT_TIMEOUT = 5.0
REPL_TIMEOUT = 300.0
REPL_PAUSE_SECONDS = 0.0
MAX_REPL_MODULES = 0  # 0 means unlimited
MAX_REPL_BATCH = 1  # Inspect one runtime module completely before moving to the next.
MAX_REPL_VFS_REQUEST_BATCH = 1
MAX_REPL_OBJECTS_PER_MODULE = 0  # 0 means unlimited
MAX_REPL_VFS_DIRECTORIES = 0  # 0 means unlimited per run
MAX_REPL_VFS_ENTRIES_PER_DIRECTORY = 0  # 0 means all entries
MAX_REPL_VFS_SECTIONS_PER_DIRECTORY = 0  # legacy setting; all candidates are inspected
MAX_REPL_VFS_SECTION_NODES = 0  # 0 means all nodes (depth remains bounded)
MAX_REPL_RESPONSE_SIZE = 256 * 1024 * 1024
def ensure_directories():
    # Create application-owned working/output folders on every startup.
    # RES_DIR is separate from the original game client's configured res_root.
    for path in [CONFIG_DIR, LOG_DIR, WOTDATA_DIR, TEMP_DIR, RES_DIR]:
        if not os.path.isdir(path):
            os.makedirs(path)



def to_unicode(value):
    if value is None:
        return u''
    else:
        try:
            unicode_type = unicode
        except NameError:
            unicode_type = str

        if isinstance(value, unicode_type):
            return value
        try:
            return value.decode('utf-8')
        except Exception:
            try:
                return unicode_type(value, errors='replace')
            except Exception:
                return unicode_type(str(value))

        return


def now_string():
    return datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')


def log_message(message):
    try:
        ensure_directories()
        with open(LOG_PATH, 'ab') as stream:
            line = '[%s] %s\n' % (now_string(), to_unicode(message))
            try:
                line = line.encode('utf-8', 'replace')
            except Exception:
                pass

            stream.write(line)
    except Exception:
        pass


class Settings(object):

    def __init__(self):
        self.host = DEFAULT_HOST
        self.port = DEFAULT_PORT
        self.repl_timeout = REPL_TIMEOUT
        self.client_root = u''
        self.res_root = u''
        self.python27_path = u'C:\\Python27\\python.exe'
        self.load()

    def load(self):
        try:
            with open(SETTINGS_PATH, 'rb') as stream:
                raw = stream.read()
            data = json.loads(raw.decode('utf-8'))
            self.host = data.get('host', self.host)
            self.port = int(data.get('port', self.port))
            self.repl_timeout = float(data.get('repl_timeout', REPL_TIMEOUT))
            self.client_root = _text(data.get('client_root', self.client_root))
            self.res_root = _text(data.get('res_root', self.res_root))
            if not self.res_root and self.client_root:
                if os.path.basename(os.path.normpath(self.client_root)).lower() == 'res':
                    self.res_root = self.client_root
                else:
                    candidate = os.path.join(self.client_root, 'res')
                    if os.path.isdir(candidate):
                        self.res_root = candidate
            if not self.client_root and self.res_root:
                self.client_root = os.path.dirname(os.path.normpath(self.res_root))
            self.python27_path = _text(data.get('python27_path', self.python27_path))
        except Exception:
            pass

    def save(self):
        data = {'host': self.host, 'port': self.port,
                'repl_timeout': self.repl_timeout,
                'client_root': self.client_root,
                'res_root': self.res_root,
                'python27_path': self.python27_path}
        _atomic_write(SETTINGS_PATH, json.dumps(
            data, indent=2, sort_keys=True).encode('utf-8'))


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
        mode = 'Full Scan' if self.full_scan else 'Scan / resume'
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
                    u'Analyzed: %d; unchanged/checkpointed: %d; errors: %d' % (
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
                u'Finished: analyzed %d; checkpointed/skipped %d; errors %d; complete %s' % (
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
        self.runtime_inspected_modules = {}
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

    def _read_checkpoint(self, name, default_value):
        path = self._checkpoint_path(name)
        try:
            with open(path, 'rb') as stream:
                return json.loads(stream.read().decode('utf-8'))
        except Exception:
            return default_value

    def _write_checkpoint(self, name, payload):
        path = self._checkpoint_path(name)
        _atomic_write(path, _json_bytes(payload))

    def _load_runtime_checkpoints(self):
        vfs_data = self._read_checkpoint('vfs_resources.json', {'inspected': []})
        if int(vfs_data.get('version', 0) or 0) < 3:
            self.vfs_inspected_sections = set()
        else:
            self.vfs_inspected_sections = set(
                _text(item).strip('/') for item in vfs_data.get('inspected', [])
                if item and not _is_excluded_vfs_path(item))
        module_data = self._read_checkpoint('runtime_modules.json', {'version': 3, 'inspected': {}})
        if int(module_data.get('version', 0) or 0) < 3:
            self.runtime_inspected_modules = {}
        else:
            self.runtime_inspected_modules = dict(module_data.get('inspected', {}))

    def _write_runtime_checkpoints(self):
        self._write_checkpoint('vfs_resources.json', {'version': 3,
         'inspected': sorted(self.vfs_inspected_sections),
         'updated_at': now_string()})
        self._write_checkpoint('runtime_modules.json', {'version': 3,
         'inspected': self.runtime_inspected_modules,
         'updated_at': now_string()})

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
            # A REPL transport failure ends the runtime stage; completed static records
            # remain checkpointed and the next Scan can resume safely.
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
        script = '\nimport sys, types, json\n_names = %s\n_max_objects = %d\n_sensitive = %s\n_output = []\n\ndef _safe_text(value, limit):\n    try:\n        if value is None:\n            return ""\n        if isinstance(value, unicode):\n            result = value\n        else:\n            result = unicode(value, "utf-8", "replace")\n        return result[:limit]\n    except Exception:\n        try:\n            return str(value)[:limit]\n        except Exception:\n            return "<unavailable>"\n\ndef _type_name(value):\n    try:\n        cls = type(value)\n        module_name = getattr(cls, "__module__", "") or ""\n        name = getattr(cls, "__name__", "") or str(cls)\n        return _safe_text(module_name + "." + name, 300)\n    except Exception:\n        return "unknown"\n\ndef _safe_doc(value):\n    try:\n        return _safe_text(getattr(value, "__doc__", "") or "", 2000)\n    except Exception:\n        return ""\n\ndef _safe_signature(value):\n    try:\n        target = getattr(value, "im_func", value)\n        code = getattr(target, "func_code", None)\n        if code is None:\n            code = getattr(target, "__code__", None)\n        if code is None:\n            return ""\n        names = list(code.co_varnames[:code.co_argcount])\n        flags = code.co_flags\n        pos = code.co_argcount\n        if flags & 4 and len(code.co_varnames) > pos:\n            names.append("*" + code.co_varnames[pos])\n            pos += 1\n        if flags & 8 and len(code.co_varnames) > pos:\n            names.append("**" + code.co_varnames[pos])\n        defaults = getattr(target, "func_defaults", None)\n        if defaults:\n            count = min(len(defaults), len(names))\n            start = len(names) - count\n            for index in range(start, len(names)):\n                names[index] += "=" + _safe_text(defaults[index], 80)\n        return "(" + ", ".join(names) + ")"\n    except Exception:\n        return ""\n\ndef _safe_signature_details(value):\n    """Read Python code metadata; never invoke the callable."""\n    try:\n        target = getattr(value, "im_func", value)\n        code = getattr(target, "func_code", None)\n        if code is None:\n            code = getattr(target, "__code__", None)\n        if code is None:\n            return {"kind": "native_callable",\n                    "callable_type": _type_name(value),\n                    "doc_signature": _safe_doc(value)}\n        defaults = getattr(target, "func_defaults", None)\n        if defaults is None:\n            defaults = getattr(target, "__defaults__", None)\n        safe_defaults = []\n        for default in list(defaults or ()):\n            if default is None or isinstance(default, (bool, int, float, str, unicode)):\n                safe_defaults.append(_safe_text(default, 80))\n            else:\n                safe_defaults.append("<default:" + _type_name(default) + ">")\n        result = {\n            "kind": "python_code_object",\n            "arg_count": int(code.co_argcount),\n            "argument_names": list(code.co_varnames[:code.co_argcount]),\n            "defaults": safe_defaults,\n            "varargs": bool(code.co_flags & 4),\n            "varkw": bool(code.co_flags & 8),\n            "filename": _safe_text(getattr(code, "co_filename", ""), 1000),\n            "first_line": int(getattr(code, "co_firstlineno", 0) or 0),\n            "code_flags": int(code.co_flags)\n        }\n        kwonly = getattr(code, "co_kwonlyargcount", None)\n        if kwonly is not None:\n            result["kwonly_arg_count"] = int(kwonly)\n        return result\n    except Exception:\n        return {"kind": "signature_metadata_unavailable"}\n\ndef _add(rows, qualified, name, kind, module_name, doc="", signature="",\n         repr_text="", attributes=None):\n    if _max_objects and len(rows) >= _max_objects:\n        return\n    rows.append({\n        "qualified_name": _safe_text(qualified, 1000),\n        "name": _safe_text(name, 300),\n        "kind": kind,\n        "module": _safe_text(module_name, 500),\n        "doc": _safe_text(doc, 2000),\n        "signature": _safe_text(signature, 1000),\n        "repr_text": _safe_text(repr_text, 500),\n        "attributes": attributes or {},\n        "source": "REPL",\n        "status": "INSPECTED",\n        "verification_status": "INSPECTED",\n        "evidence_type": "RUNTIME_INTROSPECTION"\n    })\n\ndef _is_class(value):\n    try:\n        return isinstance(value, type) or isinstance(value, types.ClassType)\n    except Exception:\n        return isinstance(value, type)\n\ndef _is_function(value):\n    allowed = [\n        types.FunctionType, types.BuiltinFunctionType,\n        types.BuiltinMethodType\n    ]\n    try:\n        allowed.append(types.MethodType)\n    except Exception:\n        pass\n    try:\n        allowed.append(types.UnboundMethodType)\n    except Exception:\n        pass\n    try:\n        return isinstance(value, tuple(allowed))\n    except Exception:\n        return False\n\ndef _is_sensitive(name):\n    lower = _safe_text(name, 300).lower()\n    return any(part in lower for part in _sensitive)\n\n_forbidden_objects = set()\n_bw_module = sys.modules.get("BigWorld")\nif _bw_module is not None:\n    try:\n        _bw_namespace = vars(_bw_module)\n        for _forbidden_name in ("quit", "restartGame", "disconnect", "resetEntityManager", "clearAllSpaces"):\n            if _forbidden_name in _bw_namespace:\n                _forbidden_objects.add(id(_bw_namespace[_forbidden_name]))\n    except Exception:\n        pass\n\ndef _is_forbidden_bigworld_value(module_name, name, value):\n    forbidden = ("quit", "restartgame", "disconnect", "resetentitymanager", "clearallspaces")\n    if module_name == "BigWorld" and _safe_text(name, 300).lower() in forbidden:\n        return True\n    if id(value) in _forbidden_objects:\n        return True\n    if not _is_function(value):\n        return False\n    try:\n        origin = _safe_text(getattr(value, "__module__", "") or "", 100).lower()\n        target = _safe_text(getattr(value, "__name__", "") or "", 100).lower()\n        return origin == "bigworld" and target in forbidden\n    except Exception:\n        return False\n\nfor _module_name in _names:\n    _module = sys.modules.get(_module_name)\n    if _module is None:\n        continue\n    try:\n        _namespace = vars(_module)\n    except Exception:\n        _namespace = {}\n    _rows = []\n    _rels = []\n    _module_path = _safe_text(_namespace.get("__file__", ""), 1000)\n    _module_doc = _safe_doc(_module)\n    _module_attr_names = [\n        str(key) for key, value in _namespace.items()\n        if (not str(key).startswith("__") and\n            not _is_forbidden_bigworld_value(_module_name, key, value))\n    ]\n    _module_attrs = sorted(_module_attr_names)[:300]\n    _add(\n        _rows, _module_name, _module_name, "module",\n        _module_name, _module_doc, "",\n        _module_path,\n        {"attribute_names": _module_attrs,\n         "attribute_count": len(_module_attr_names)}\n    )\n\n    for _key, _value in list(_namespace.items()):\n        _key_text = _safe_text(_key, 300)\n        if _is_forbidden_bigworld_value(_module_name, _key, _value):\n            continue\n        if _key_text.startswith("__") or _key == "__builtins__":\n            continue\n        _qualified = _module_name + "." + _key_text\n        if (_is_sensitive(_key) and\n                not isinstance(_value, types.ModuleType) and\n                not _is_class(_value) and not _is_function(_value)):\n            _add(_rows, _qualified, _key_text, "redacted_sensitive",\n                 _module_name, "", "", "",\n                 {"value_collected": False, "value_type": _type_name(_value)})\n            continue\n        if isinstance(_value, types.ModuleType):\n            _target = _safe_text(getattr(_value, "__name__", _key), 500)\n            _rels.append({\n                "source_name": _module_name,\n                "target_name": _target,\n                "relation_type": "IMPORTS",\n                "evidence": "Runtime module namespace reference",\n                "source_file": "REPL",\n                "line_number": 0\n            })\n            continue\n\n        if _is_class(_value):\n            _bases = []\n            try:\n                for _base in getattr(_value, "__bases__", ()):\n                    _base_name = getattr(_base, "__module__", "") + "." + \\\n                                 getattr(_base, "__name__", str(_base))\n                    _bases.append(_safe_text(_base_name, 500))\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _base_name,\n                        "relation_type": "INHERITS",\n                        "evidence": "Runtime class __bases__",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n            except Exception:\n                pass\n            try:\n                _class_dict = vars(_value)\n            except Exception:\n                _class_dict = {}\n            _class_attr_names = [\n                str(key) for key, value in _class_dict.items()\n                if (not str(key).startswith("__") and\n                    not _is_forbidden_bigworld_value(_module_name, key, value))\n            ]\n            _class_attrs = sorted(_class_attr_names)[:300]\n            _add(\n                _rows, _qualified, _key, "class",\n                _module_name, _safe_doc(_value), "",\n                "", {"bases": _bases, "attribute_names": _class_attrs,\n                     "attribute_count": len(_class_attr_names)}\n            )\n\n            for _member_name, _member in list(_class_dict.items()):\n                if _is_forbidden_bigworld_value(_module_name, _member_name, _member):\n                    continue\n                if str(_member_name).startswith("__"):\n                    continue\n                if isinstance(_member, staticmethod) or isinstance(_member, classmethod):\n                    try:\n                        _member = _member.__get__(None, _value)\n                    except Exception:\n                        continue\n                _member_qname = _qualified + "." + str(_member_name)\n                if _is_function(_member):\n                    _add(\n                        _rows, _member_qname, _member_name, "method",\n                        _module_name, _safe_doc(_member),\n                        _safe_signature(_member), "",\n                        {"owner_class": _qualified, "signature_details": _safe_signature_details(_member)}\n                    )\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _member_qname,\n                        "relation_type": "DECLARES_METHOD",\n                        "evidence": "Runtime class dictionary",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n                elif isinstance(_member, property):\n                    _add(\n                        _rows, _member_qname, _member_name, "property",\n                        _module_name, _safe_doc(_member), "", "",\n                        {"owner_class": _qualified,\n                         "has_getter": bool(_member.fget),\n                         "has_setter": bool(_member.fset),\n                         "has_deleter": bool(_member.fdel)}\n                    )\n                    _rels.append({\n                        "source_name": _qualified,\n                        "target_name": _member_qname,\n                        "relation_type": "DECLARES_PROPERTY",\n                        "evidence": "Runtime property descriptor",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n            continue\n\n        if _is_function(_value):\n            _add(\n                _rows, _qualified, _key, "function",\n                _module_name, _safe_doc(_value),\n                _safe_signature(_value), "",\n                {"callable": True, "signature_details": _safe_signature_details(_value)}\n            )\n            continue\n\n        if isinstance(_value, (str, int, float, bool, type(None))):\n            _simple_repr = _safe_text(_value, 200)\n            _add(\n                _rows, _qualified, _key, "constant",\n                _module_name, "", "", _simple_repr,\n                {"value_type": _type_name(_value)}\n            )\n            continue\n\n        # Inspect only an already-present module global instance. Do not\n        # invoke properties, methods, descriptors or custom repr functions.\n        _value_type = _type_name(_value)\n        if _value_type.startswith(("builtins.", "__builtin__.", "exceptions.")):\n            continue\n        try:\n            _instance_dict = object.__getattribute__(_value, "__dict__")\n        except Exception:\n            _instance_dict = None\n        if isinstance(_instance_dict, dict):\n            _instance_attr_names = []\n            for _attr_name, _attr_value in list(_instance_dict.items()):\n                if _is_sensitive(_attr_name):\n                    continue\n                _instance_attr_names.append({\n                    "name": _safe_text(_attr_name, 200),\n                    "type": _type_name(_attr_value)\n                })\n                if len(_instance_attr_names) >= 100:\n                    break\n            _add(\n                _rows, _qualified, _key, "runtime_instance",\n                _module_name, "", "", "",\n                {"class": _value_type,\n                 "attribute_names": _instance_attr_names,\n                 "attribute_count": len(_instance_dict)}\n            )\n            _rels.append({\n                "source_name": _module_name,\n                "target_name": _value_type,\n                "relation_type": "EXPOSES_RUNTIME_INSTANCE",\n                "evidence": "Instance found in module global namespace",\n                "source_file": "REPL",\n                "line_number": 0\n            })\n\n    # Explicitly allow one known read-only BigWorld accessor.\n    # This is the only discovered callable invoked by the runtime scanner.\n    if _module_name == "BigWorld":\n        _player_getter = _namespace.get("player")\n        if callable(_player_getter):\n            try:\n                _player = _player_getter()\n                if _player is not None:\n                    _player_class = type(_player)\n                    _player_type = _type_name(_player)\n                    _player_attrs = []\n                    try:\n                        _player_dict = object.__getattribute__(_player, "__dict__")\n                    except Exception:\n                        _player_dict = {}\n                    if isinstance(_player_dict, dict):\n                        for _attr_name, _attr_value in list(_player_dict.items()):\n                            if _is_sensitive(_attr_name):\n                                continue\n                            _player_attrs.append({\n                                "name": _safe_text(_attr_name, 200),\n                                "type": _type_name(_attr_value)\n                            })\n                            if len(_player_attrs) >= 100:\n                                break\n                    _player_qname = "BigWorld.player()"\n                    _add(\n                        _rows, _player_qname, "player()", "runtime_object",\n                        "BigWorld", "", "", "",\n                        {"class": _player_type,\n                         "attribute_names": _player_attrs,\n                         "attribute_count": len(_player_dict)\n                         if isinstance(_player_dict, dict) else 0}\n                    )\n                    _rels.append({\n                        "source_name": "BigWorld",\n                        "target_name": _player_type,\n                        "relation_type": "INSTANCE_OF",\n                        "evidence": "Explicit read-only BigWorld.player() accessor",\n                        "source_file": "REPL",\n                        "line_number": 0\n                    })\n                    try:\n                        _player_class_dict = vars(_player_class)\n                    except Exception:\n                        _player_class_dict = {}\n                    for _member_name, _member in list(_player_class_dict.items()):\n                        if _is_forbidden_bigworld_value("BigWorld", _member_name, _member):\n                            continue\n                        if str(_member_name).startswith("__"):\n                            continue\n                        if isinstance(_member, staticmethod) or isinstance(_member, classmethod):\n                            try:\n                                _member = _member.__get__(None, _player_class)\n                            except Exception:\n                                continue\n                        if _is_function(_member):\n                            _member_qname = _player_type + "." + str(_member_name)\n                            _add(\n                                _rows, _member_qname, _member_name, "runtime_method",\n                                "BigWorld", _safe_doc(_member),\n                                _safe_signature(_member), "",\n                                {"owner_class": _player_type, "signature_details": _safe_signature_details(_member)}\n                            )\n            except Exception:\n                pass\n\n    _output.append({\n        "module": _module_name,\n        "path": _module_path,\n        "objects": _rows,\n        "relationships": _rels,\n        "truncated": bool(_max_objects and len(_rows) >= _max_objects)\n    })\n\nprint(json.dumps(_output, ensure_ascii=True))\n' % (json.dumps(module_names), int(MAX_REPL_OBJECTS_PER_MODULE), repr(list(self.SENSITIVE_NAME_PARTS)))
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

    def _build_vfs_directory_script(self, directory, inspected_paths = None):
        """Build one small, read-only ResMgr inventory job."""
        return '''\nimport json, os\n_result = {"directory": %s, "entries": [], "sections": [], "error": ""}\n_skip_paths = set(%s)\ntry:\n    import sys\n    ResMgr = sys.modules.get("ResMgr")\n    if ResMgr is None:\n        raise ImportError("ResMgr is not already loaded; no import was attempted")\nexcept Exception as _exc:\n    _result["error"] = "ResMgr unavailable: " + str(_exc)\n    print(json.dumps(_result, ensure_ascii=True))\nelse:\n    _path = %s\n    try:\n        try:\n            _raw = ResMgr.readDirectory(_path)\n        except Exception as _read_error:\n            if _path:\n                raise\n            # Some BigWorld builds do not expose readDirectory('') but do\n            # expose the root DataSection. Enumerate it by index as a fallback.\n            try:\n                _root_section = ResMgr.openSection("")\n                _root_keys = list(_root_section.keys())\n                _raw = []\n                for _root_index in range(len(_root_keys)):\n                    _root_child = _root_section.child(_root_index)\n                    _raw.append(_root_child.name)\n            except Exception:\n                raise _read_error\n        if not _path and not _raw:\n            try:\n                _root_section = ResMgr.openSection("")\n                _root_keys = list(_root_section.keys())\n                if not _root_keys:\n                    raise RuntimeError("Root DataSection has no entries")\n                _raw = []\n                for _root_index in range(len(_root_keys)):\n                    _root_child = _root_section.child(_root_index)\n                    _raw.append(_root_child.name)\n            except Exception as _fallback_error:\n                raise RuntimeError("Root listing and DataSection fallback unavailable: " + str(_fallback_error))\n        _items = []\n        if isinstance(_raw, (list, tuple)):\n            for _part in _raw:\n                if isinstance(_part, (list, tuple)):\n                    _items.extend(list(_part))\n                else:\n                    _items.append(_part)\n        elif _raw:\n            _items = [_raw]\n        _seen = set()\n        _files = []\n        for _entry in _items:\n            try:\n                if isinstance(_entry, unicode):\n                    _name = _entry\n                else:\n                    _name = unicode(_entry, "utf-8", "replace")\n            except Exception:\n                _name = str(_entry)\n            _name = _name.strip().replace(chr(92), "/")\n            if not _name or _name in _seen:\n                continue\n            _seen.add(_name)\n            _clean_name = _name.strip("/")\n            _base = _path.rstrip("/")\n            if _base and (_clean_name == _base or _clean_name.startswith(_base + "/")):\n                _full = _clean_name\n            else:\n                _full = (_base + "/" if _base else "") + _clean_name\n            _parts = [part.lower() for part in _full.replace(chr(92), "/").strip("/").split("/") if part and part != "."]\n            if any(part == ".." for part in _parts):\n                continue\n            if _parts and _parts[0] in ("mods", "res_mods"):\n                continue\n            try:\n                _is_dir = bool(ResMgr.isDir(_full))\n            except Exception:\n                _is_dir = _name.endswith("/")\n            try:\n                _is_file = bool(ResMgr.isFile(_full))\n            except Exception:\n                _is_file = not _is_dir\n            _ext = os.path.splitext(_name)[1].lower()\n            _kind = "directory" if _is_dir else ("file" if _is_file else "unknown")\n            _result["entries"].append({\n                "name": _name, "path": _full, "kind": _kind,\n                "extension": _ext\n            })\n            if (_is_file and _full not in _skip_paths and\n                    _ext in (".xml", ".gui", ".def", ".json", ".visual", ".model", ".visual_processed", ".xml_processed", ".primitives_processed")):\n                pass  # Detailed resource inspection is deferred to the offline resource pipeline.\n            if %d and len(_result["entries"]) >= %d:\n                break\n\n        def _safe_value(_section):\n            try:\n                _method = getattr(_section, "asString", None)\n                _value = _method() if callable(_method) else _method\n                if _value is None:\n                    return ""\n                if isinstance(_value, unicode):\n                    return _value[:500]\n                return unicode(_value, "utf-8", "replace")[:500]\n            except Exception:\n                return ""\n\n        def _walk(_root, _prefix, _out):\n            # Iterative traversal avoids arbitrary node/depth caps and Python\n            # recursion limits while keeping each REPL request serialized.\n            _stack = [(_root, _prefix)]\n            while _stack:\n                _section, _section_prefix = _stack.pop()\n                try:\n                    _keys = list(_section.keys())\n                except Exception:\n                    _keys = []\n                _children = []\n                for _index in range(len(_keys) - 1, -1, -1):\n                    try:\n                        _key_text = unicode(_keys[_index])\n                        _child = _section.child(_index)\n                    except Exception:\n                        continue\n                    _child_path = _section_prefix + "/" + _key_text\n                    _value = _safe_value(_child)\n                    if _value:\n                        _out.append({"path": _child_path, "value": _value})\n                    _children.append((_child, _child_path))\n                _stack.extend(_children)\n\n        # Prioritise primitive sections for inventory; detailed decoding runs in the offline resource pipeline.
        _files.sort(key=lambda _item: (0 if _item.lower().endswith('.primitives_processed') else 1, _item.lower()))
        for _file_path in _files:\n            _section_result = {"path": _file_path, "nodes": [], "error": ""}\n            try:\n                _section = ResMgr.openSection(_file_path)\n                if _section is None:\n                    _section_result["error"] = "openSection returned None"\n                else:\n                    _walk(_section, "", _section_result["nodes"])\n            except Exception as _exc:\n                _section_result["error"] = str(_exc)[:1000]\n            _result["sections"].append(_section_result)\n    except Exception as _exc:\n        _result["error"] = str(_exc)[:2000]\nprint(json.dumps(_result, ensure_ascii=True))\n''' % (repr(_text(directory)),
         repr(list(inspected_paths or [])),
         repr(_text(directory)),
         int(bool(MAX_REPL_VFS_ENTRIES_PER_DIRECTORY)),
         int(MAX_REPL_VFS_ENTRIES_PER_DIRECTORY))

    def _run_vfs_research(self, force_full = False):
        """Breadth-first VFS inventory with serialized requests and durable checkpoints."""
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
        state_dir = os.path.join(self.checkpoint_root, 'vfs')
        if not os.path.isdir(state_dir):
            os.makedirs(state_dir)
        state_path = os.path.join(state_dir, 'scan_state.json')
        completed_paths = []
        pending = list(roots)
        root_discovery_error = ''
        self._load_runtime_checkpoints()
        try:
            with open(state_path, 'rb') as state_stream:
                saved_state = json.loads(state_stream.read().decode('utf-8'))
            if int(saved_state.get('version', 0) or 0) < 3:
                force_full = True
            root_discovery_error = _text(saved_state.get('root_discovery_error', ''))
            if root_discovery_error and not force_full:
                self.errors += 1
            completed_paths = [
                path for path in saved_state.get('completed', [])
                if not _is_excluded_vfs_path(path)]
            saved_pending = [
                path for path in saved_state.get('pending', [])
                if not _is_excluded_vfs_path(path)]
            if force_full:
                completed_paths = []
                pending = list(roots)
                root_discovery_error = ''
                self.vfs_inspected_sections = set()
                self._write_runtime_checkpoints()
                self.emit(u'REPL: Full Scan is rebuilding the VFS inventory.')
            elif saved_state.get('status') == 'complete':
                saved_completed = saved_state.get('completed', list(roots))
                completed_paths = [
                    path for path in saved_completed
                    if not _is_excluded_vfs_path(path)]
                if len(completed_paths) != len(saved_completed):
                    completed_paths = []
                    pending = list(roots)
                    self.vfs_inspected_sections = set()
                    self._write_runtime_checkpoints()
                    self.emit(u'REPL: Legacy VFS checkpoint contained excluded mod paths; rebuilding the filtered inventory.')
                else:
                    pending = []
                    self.emit(u'REPL: VFS inventory is already complete; Scan will skip it. Use Full Scan to refresh VFS resources.')
            elif saved_pending:
                pending = saved_pending
                self.emit(u'REPL: resuming saved VFS research queue.')
        except Exception:
            pass

        completed_set = set(completed_paths)
        # Sanitize both fresh and restored queues. This also removes entries
        # left by older versions that explicitly scanned mods/res_mods.
        pending = [
            path for path in pending
            if path not in completed_set and not _is_excluded_vfs_path(path)]
        completed_paths = [
            path for path in completed_paths
            if not _is_excluded_vfs_path(path)]
        completed_set = set(completed_paths)
        queued = set(completed_paths)
        queued.update(pending)
        completed = len(completed_paths)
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

        def _save_vfs_state(status):
            pending_checkpoint = [item[0] for item in request_buffer]
            pending_checkpoint.extend(pending[pending_index:])
            for failed_path in failed_paths:
                if failed_path not in pending_checkpoint:
                    pending_checkpoint.append(failed_path)
            payload = {'version': 3, 'status': status,
             'completed': completed_paths,
             'pending': pending_checkpoint,
             'root_discovery_error': root_discovery_error,
             'updated_at': now_string()}
            _atomic_write(state_path, _json_bytes(payload))

        def _write_vfs_checkpoint():
            self._write_checkpoint('vfs_resources.json', {'version': 3,
             'inspected': sorted(self.vfs_inspected_sections),
             'updated_at': now_string()})

        def _flush_vfs_checkpoints(status):
            if self.wotdata_store is not None:
                try:
                    self.wotdata_store.flush_index()
                except Exception:
                    self.emit(u'WARNING: periodic wotdata index flush failed: %s' % to_unicode(traceback.format_exc()[-500:]))
            _write_vfs_checkpoint()
            _save_vfs_state(status)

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
                self.emit(u'REPL: per-run VFS directory limit reached (%d); remaining paths were saved for the next Scan.' % MAX_REPL_VFS_DIRECTORIES)
                break
            if not request_buffer:
                batch_limit = MAX_REPL_VFS_REQUEST_BATCH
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
                    self.emit(u'REPL transport failure during VFS batch; preserving progress: %s' % to_unicode(exc))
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
                # response or an old checkpoint unexpectedly contains them.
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
                _flush_vfs_checkpoints('running')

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

        final_status = 'stopped' if self.stop_event.is_set() else ('partial' if failed_paths else ('pending' if request_buffer or pending_index < len(pending) else 'complete'))
        _write_vfs_checkpoint()
        _save_vfs_state(final_status)
        pending_count = len(request_buffer) + max(0, len(pending) - pending_index) + len(failed_paths)
        self.emit(u'REPL: VFS inventory ended. Directories: %d; pending or failed: %d; errors: %d.%s' % (
            completed, pending_count, failures,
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
                self._load_runtime_checkpoints()
                if self.full_scan:
                    self.vfs_inspected_sections = set()
                    self.runtime_inspected_modules = {}
                    self._write_runtime_checkpoints()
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
                pending_modules = []
                for module_name in game_modules:
                    module_path = module_paths.get(module_name, '')

                    needs_review = False
                    if self.wotdata_store is not None:
                        try:
                            needs_review = self.wotdata_store.module_needs_review(module_name)
                        except Exception:
                            needs_review = False
                    if (self.full_scan or
                            self.runtime_inspected_modules.get(module_name) != module_path or
                            needs_review):
                        pending_modules.append(module_name)

                game_modules = pending_modules
                pending_set = set(game_modules)
                for module_row in modules:
                    module_name = _text(module_row.get('name', ''))
                    if module_name and module_name not in pending_set:
                        self._progress_node('runtime.module:' + module_name,
                            module_name, 'runtime_module', 'runtime.modules',
                            'INSPECTED', 2, {'checkpoint': 'previously_inspected'})
                self.emit(u'REPL: modules discovered: %d; loaded modules selected for deep inspection: %d; already inspected and skipped: %d.' % (len(modules), len(game_modules), max(0, len([ item for item in modules if item.get('game') ]) - len(game_modules))))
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
                            if module_name:
                                module_path = module_paths.get(module_name, '')

                                # Only checkpoint a module after an untruncated pass.
                                # A truncated module remains eligible for the next Scan.
                                if item.get('truncated'):
                                    self.runtime_inspected_modules.pop(module_name, None)
                                else:
                                    self.runtime_inspected_modules[module_name] = module_path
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

                    self._write_runtime_checkpoints()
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
                    if write_research_guidance is not None:
                        try:
                            guidance_path = write_research_guidance(WOTDATA_DIR)
                            self.emit(u'REPL: refreshed research instructions with saved runtime API findings: %s' % to_unicode(guidance_path))
                        except Exception:
                            self.emit(u'WARNING: could not refresh runtime-informed research instructions: %s' % to_unicode(traceback.format_exc()[-700:]))
                    self.emit(u'REPL: Core/runtime discovery stage finished; starting ResMgr directory discovery.')
                    self._run_vfs_research(self.full_scan)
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


class WoTApiBrowser(object):

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry('1450x900')
        ensure_directories()
        log_message(u'APP_START: browser process started; base directory=%s' % BASE_DIR)
        self.settings = Settings()
        self.tree_loading = set()
        self.live_progress_items = {}
        self.live_progress_data = {}
        self.live_progress_groups = {}
        self.ui_queue = Queue.Queue()
        self.stop_event = threading.Event()
        self.scan_thread = None
        self.scan_active = False
        self.scan_mode = None
        self.closing = False
        self.wotdata_store = None
        self.wotdata_ready = False
        self.wotdata_error = ''
        self.repl_client = REPLClient(self.settings.host, self.settings.port)
        self.repl_connected = False
        self.repl_connecting = False
        self.search_var = tk.StringVar()
        self.host_var = tk.StringVar(value=self.settings.host)
        self.port_var = tk.StringVar(value=str(self.settings.port))
        self.client_root_var = tk.StringVar(value=self.settings.client_root)
        self.res_root_var = tk.StringVar(value=self.settings.res_root)
        self.python27_var = tk.StringVar(value=self.settings.python27_path)
        self.client_map_valid = False
        self.package_scan_active = False
        self.package_scan_thread = None
        self.client_map_active = False
        self.client_map_thread = None
        self.resource_export_active = False
        self.resource_export_thread = None
        self.status_var = tk.StringVar(value=u'Ready')
        self.progress_var = tk.StringVar(value='')
        self.scan_stage_var = tk.StringVar(value=u'Idle')
        self.scan_detail_var = tk.StringVar(value=u'')
        self.scan_file_var = tk.StringVar(value=u'')
        self.scan_metrics_var = tk.StringVar(value=u'')
        self.static_metrics_var = tk.StringVar(value=u'Static scripts: idle')
        self.tree_items = {}
        self.build_ui()
        self.client_root_var.trace('w', self.on_client_root_changed)
        self.res_root_var.trace('w', self.on_client_root_changed)
        self.refresh_scan_readiness()
        self.status_var.set(u'Preparing JSON/Markdown/JSONL knowledge store...')
        maintenance_thread = threading.Thread(target=self.initialize_wotdata_store)
        maintenance_thread.daemon = True
        maintenance_thread.start()
        self.show_text(u'WoT API Browser is ready.\n\nThe selected Game res folder is a read-only source used to export .py/.pyc files into the separate project-local wot_api_browser\\res folder. Full Scan starts with live runtime/native/VFS discovery, then analyzes res\\scripts, remaining Python source, contracts and resources. Scan resumes the current ordered phase. Existing knowledge is merged, not erased. Use reset_knowledge_base.py for a clean baseline while preserving settings and resource maps. The game client is never closed, restarted, or moved into battle.')
        self.load_tree()
        self.root.after(100, self.process_queue)
        self.root.protocol('WM_DELETE_WINDOW', self.on_close)
        return

    def initialize_wotdata_store(self):
        started = time.time()
        log_message(u'WOTDATA_INIT_START: opening knowledge store at %s' % WOTDATA_DIR)
        try:
            if WotDataStore is None:
                raise RuntimeError('wotdata helper unavailable: ' + WOTDATA_IMPORT_ERROR)
            log_message(u'WOTDATA_INIT: validating index and checking Markdown format; this may take time on first launch.')
            store = WotDataStore(
                WOTDATA_DIR,
                progress_callback=lambda message: log_message(message)
            )
            elapsed = time.time() - started
            log_message(u'WOTDATA_INIT_READY: knowledge store initialized successfully in %.1f seconds.' % elapsed)
            self.ui_queue.put(('wotdata_ready', store, ''))
        except Exception:
            error_text = traceback.format_exc()
            log_message(u'WOTDATA_INIT_FAILED: %s' % to_unicode(error_text))
            self.ui_queue.put(('wotdata_ready', None, error_text))

    def build_ui(self):
        top = ttk.Frame(self.root, padding=5)
        top.pack(fill=tk.X)
        ttk.Label(top, text=u'REPL:').pack(side=tk.LEFT, padx=(15, 2))
        ttk.Entry(top, textvariable=self.host_var, width=15).pack(side=tk.LEFT)
        ttk.Entry(top, textvariable=self.port_var, width=6).pack(side=tk.LEFT, padx=3)
        self.connect_button = ttk.Button(top, text=u'Connect', command=self.connect_repl)
        self.connect_button.pack(side=tk.LEFT, padx=3)
        self.repl_status_label = ttk.Label(top, text=u'Disconnected')
        self.repl_status_label.pack(side=tk.LEFT, padx=5)
        self.full_scan_button = ttk.Button(top, text=u'Full Scan', command=lambda : self.start_scan('full'), state=tk.DISABLED)
        self.full_scan_button.pack(side=tk.LEFT, padx=3)
        self.scan_button = ttk.Button(top, text=u'Scan', command=lambda : self.start_scan('incremental'), state=tk.DISABLED)
        self.scan_button.pack(side=tk.LEFT, padx=3)
        self.stop_button = ttk.Button(top, text=u'Stop Scan', command=self.stop_scan, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT)
        self.tool_button = ttk.Button(top, text=u'Tool', command=self.open_tools)
        self.tool_button.pack(side=tk.RIGHT, padx=6)
        self.model_viewer_button = ttk.Button(top, text=u'Model Viewer / Extractor', command=self.open_model_viewer)
        self.model_viewer_button.pack(side=tk.RIGHT, padx=6)
        second = ttk.Frame(self.root, padding=5)
        second.pack(fill=tk.X)
        ttk.Label(second, text=u'Module search:').pack(side=tk.LEFT)
        search_entry = ttk.Entry(second, textvariable=self.search_var, width=40)
        search_entry.pack(side=tk.LEFT, padx=5)
        self.search_after_id = None
        search_entry.bind('<KeyRelease>', self.schedule_search)
        ttk.Button(second, text=u'Refresh Tree', command=self.load_tree).pack(side=tk.LEFT, padx=5)
        client_frame = ttk.LabelFrame(self.root, text=u'Game Client Resource Maps', padding=5)
        client_frame.pack(fill=tk.X, padx=5, pady=(0, 4))
        ttk.Label(client_frame, text=u'Game res folder (source):').pack(side=tk.LEFT)
        ttk.Entry(client_frame, textvariable=self.res_root_var, state='readonly').pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        ttk.Button(client_frame, text=u'Choose res', command=self.choose_res_folder).pack(
            side=tk.LEFT, padx=2)
        self.pkg_scan_button = ttk.Button(
            client_frame, text=u'Scan res', command=self.start_client_map_scan,
            state=tk.DISABLED)
        self.pkg_scan_button.pack(side=tk.LEFT, padx=2)
        self.view_res_map_button = ttk.Button(
            client_frame, text=u'View res map', command=self.show_client_maps,
            state=tk.DISABLED)
        self.view_res_map_button.pack(side=tk.LEFT, padx=2)
        self.export_scripts_button = ttk.Button(client_frame, text=u'Export Python to project res', command=self.export_python_scripts, state=tk.DISABLED)
        self.export_scripts_button.pack(side=tk.LEFT, padx=2)
        python_frame = ttk.LabelFrame(self.root, text=u'Python 2.7', padding=5)
        python_frame.pack(fill=tk.X, padx=5, pady=(0, 4))
        ttk.Label(python_frame, text=u'Interpreter:').pack(side=tk.LEFT)
        ttk.Entry(python_frame, textvariable=self.python27_var).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        ttk.Button(python_frame, text=u'Choose Python 2.7', command=self.choose_python27).pack(side=tk.LEFT, padx=2)
        ttk.Button(python_frame, text=u'Save Path', command=self.save_python27_path).pack(side=tk.LEFT, padx=2)
        self.scan_readiness_label = ttk.Label(self.root, text=u'Select client folder and build maps first')
        self.scan_readiness_label.pack(anchor=tk.W, padx=8, pady=(0, 3))
        scan_status = ttk.LabelFrame(self.root, text=u'Scan Status', padding=6)
        scan_status.pack(fill=tk.X, padx=5, pady=(0, 4))
        ttk.Label(scan_status, textvariable=self.scan_stage_var, font=('TkDefaultFont', 9, 'bold')).pack(anchor=tk.W)
        ttk.Label(scan_status, textvariable=self.scan_detail_var).pack(anchor=tk.W, pady=(2, 0))
        ttk.Label(scan_status, textvariable=self.scan_file_var).pack(anchor=tk.W, pady=(2, 0))
        ttk.Label(scan_status, textvariable=self.scan_metrics_var).pack(anchor=tk.W, pady=(2, 0))
        self.scan_progressbar = ttk.Progressbar(scan_status, orient=tk.HORIZONTAL, mode='determinate', maximum=100)
        self.scan_progressbar.pack(fill=tk.X, pady=(5, 0))
        ttk.Label(scan_status, textvariable=self.static_metrics_var).pack(anchor=tk.W, pady=(5, 0))
        self.static_progressbar = ttk.Progressbar(scan_status, orient=tk.HORIZONTAL, mode='determinate', maximum=100)
        self.static_progressbar.pack(fill=tk.X, pady=(2, 0))
        main = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        left = ttk.Frame(main)
        right = ttk.Frame(main)
        main.add(left, weight=1)
        main.add(right, weight=3)
        self.tree = ttk.Treeview(left, show='tree', selectmode='browse')
        tree_scroll = ttk.Scrollbar(left, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_select)
        self.tree.bind('<<TreeviewOpen>>', self.on_tree_open)
        self.content = tk.Text(right, wrap=tk.WORD, font=('Consolas', 10), undo=False)
        content_scroll = ttk.Scrollbar(right, orient=tk.VERTICAL, command=self.content.yview)
        self.content.configure(yscrollcommand=content_scroll.set)
        self.content.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        content_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.content.bind('<Control-a>', self.select_all)
        self.content.bind('<Control-A>', self.select_all)
        self.content.bind('<Control-c>', self.copy_content)
        self.content.bind('<Control-C>', self.copy_content)
        bottom = ttk.Frame(self.root, padding=5)
        bottom.pack(fill=tk.X)
        ttk.Label(bottom, textvariable=self.status_var).pack(side=tk.LEFT)
        ttk.Label(bottom, textvariable=self.progress_var).pack(side=tk.RIGHT)
        return



    def open_tools(self):
        if DecompileToolWindow is None:
            tkMessageBox.showerror(
                u'Tool unavailable',
                u'Could not load the decompiler tool:\\n' + to_unicode(DECOMPILE_TOOL_IMPORT_ERROR),
                parent=self.root)
            return
        DecompileToolWindow(self.root, RES_DIR, TEMP_DIR)

    def open_model_viewer(self):
        """Open the on-demand model inspection and extraction workspace."""
        catalog_path = os.path.join(WOTDATA_DIR, 'Models', 'catalog.json')
        if not os.path.isfile(catalog_path):
            tkMessageBox.showinfo(APP_TITLE,
                u'Model catalog is not available yet. Build the client resource map and run Scan.')
            return
        try:
            with open(catalog_path, 'rb') as stream:
                catalog = json.loads(stream.read().decode('utf-8'))
        except Exception:
            tkMessageBox.showerror(APP_TITLE,
                u'Could not read model catalog:\n%s' % traceback.format_exc()[-1200:])
            return

        window = tk.Toplevel(self.root)
        window.title(u'Model Viewer / Extractor')
        window.geometry('1180x720')
        window.minsize(850, 520)
        outer = ttk.Frame(window, padding=6)
        outer.pack(fill=tk.BOTH, expand=True)
        ttk.Label(outer, text=u'Model catalog: %d models. Detailed inspection runs only for the selected model.' %
                  int(catalog.get('model_count', 0))).pack(anchor=tk.W, pady=(0, 5))
        panes = ttk.PanedWindow(outer, orient=tk.HORIZONTAL)
        panes.pack(fill=tk.BOTH, expand=True)
        left = ttk.Frame(panes)
        right = ttk.Frame(panes)
        panes.add(left, weight=2)
        panes.add(right, weight=4)

        tree = ttk.Treeview(left, columns=('path',), show='tree')
        scroll = ttk.Scrollbar(left, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)

        resource_tree = ttk.Treeview(right, columns=('source', 'relation', 'size'),
                                     show='tree headings', selectmode='extended')
        resource_tree.heading('#0', text=u'Resource')
        resource_tree.heading('source', text=u'Source')
        resource_tree.heading('relation', text=u'Match')
        resource_tree.heading('size', text=u'Size')
        resource_tree.column('#0', width=390)
        resource_tree.column('source', width=90)
        resource_tree.column('relation', width=145)
        resource_tree.column('size', width=85, anchor=tk.E)
        resource_scroll = ttk.Scrollbar(right, orient=tk.VERTICAL, command=resource_tree.yview)
        resource_tree.configure(yscrollcommand=resource_scroll.set)
        resource_tree.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        resource_scroll.pack(side=tk.RIGHT, fill=tk.Y)

        details = tk.Text(right, wrap=tk.WORD, font=('Consolas', 9), height=11)
        detail_scroll = ttk.Scrollbar(right, orient=tk.VERTICAL, command=details.yview)
        details.configure(yscrollcommand=detail_scroll.set)
        details.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, pady=(5, 0))
        detail_scroll.pack(side=tk.RIGHT, fill=tk.Y, pady=(5, 0))

        model_by_iid = {}
        resource_by_iid = {}
        selected_model = {'value': None}
        busy = {'value': False}
        nation_nodes = {}
        for model in catalog.get('models', []):
            nation = model.get('nation', 'Unknown')
            nation_iid = nation_nodes.get(nation)
            if nation_iid is None:
                nation_iid = tree.insert('', 'end', text=nation, open=False)
                nation_nodes[nation] = nation_iid
            vehicle_iid = tree.insert(nation_iid, 'end',
                text='%s (%s)' % (model.get('vehicle', 'Other'),
                                  os.path.basename(model.get('model_path', ''))),
                values=(model.get('model_path', ''),), open=False)
            model_by_iid[vehicle_iid] = model

        def set_details(lines):
            details.configure(state=tk.NORMAL)
            details.delete('1.0', tk.END)
            details.insert('1.0', u'\n'.join([_text(x) for x in lines]))
            details.configure(state=tk.DISABLED)

        def show_model(event=None):
            selection = tree.selection()
            if not selection or selection[0] not in model_by_iid:
                return
            model = model_by_iid[selection[0]]
            selected_model['value'] = model
            for iid in resource_tree.get_children(''):
                resource_tree.delete(iid)
            resource_by_iid.clear()
            resources = model.get('resources', [])
            for index, resource in enumerate(resources):
                label = resource.get('path', '')
                iid = resource_tree.insert('', 'end', text=label,
                    values=(resource.get('source_type', ''),
                            resource.get('relation', ''),
                            str(resource.get('size_bytes', 0))))
                resource_by_iid[iid] = resource
            set_details([
                u'MODEL: %s' % model.get('model_path', ''),
                u'Nation / vehicle: %s / %s' % (model.get('nation', ''), model.get('vehicle', '')),
                u'Root source: %s' % model.get('source_type', ''),
                u'Package: %s' % model.get('package_path', ''),
                u'Resources: %d' % len(resources),
                u'',
                u'Known findings from the inspected american.zip sample:',
                u'- 255 models with matching .visual_processed and .primitives_processed triples.',
                u'- All 765 core resources decoded successfully in the earlier offline validation.',
                u'- Visual geometry references were consistent with primitive section names.',
                u'- .uv2 and some vertex/color streams remain UNKNOWN; no guessed interpretation is used.',
                u'',
                u'Association rules: same basename is a stronger path/name match; same-directory entries are candidates only.',
                u'PKG presence does not prove runtime precedence. REPL-only resources are observations, not local files.'
            ])

        def selected_resources():
            selection = resource_tree.selection()
            if selection:
                return [resource_by_iid[iid] for iid in selection if iid in resource_by_iid]
            model = selected_model.get('value')
            return model.get('resources', []) if model else []

        def run_background(task, success_title):
            if busy['value']:
                return
            model = selected_model.get('value')
            if not model:
                tkMessageBox.showinfo(APP_TITLE, u'Select a model first.', parent=window)
                return
            busy['value'] = True
            status_var.set(u'Working...')
            chosen_resources = selected_resources()
            result_box = {'done': False, 'result': None, 'error': None}
            def worker():
                try:
                    result_box['result'] = task(model, chosen_resources)
                except Exception:
                    result_box['error'] = traceback.format_exc()
                result_box['done'] = True
            threading.Thread(target=worker, name='ModelViewerWorker').start()
            def poll():
                if not window.winfo_exists():
                    return
                if not result_box['done']:
                    window.after(150, poll)
                    return
                busy['value'] = False
                if result_box['error']:
                    status_var.set(u'Operation failed')
                    set_details([result_box['error']])
                    tkMessageBox.showerror(APP_TITLE, result_box['error'][-1800:], parent=window)
                    return
                result = result_box['result'] or {}
                status_var.set(_text(result.get('message', success_title)))
                set_details(result.get('lines', [result.get('message', success_title)]))
            window.after(150, poll)

        def analyze_selected():
            def task(model, resources):
                from model_viewer_worker import analyze_model_resources
                result = analyze_model_resources(model, resources, self.settings.res_root,
                    TEMP_DIR, os.path.join(TEMP_DIR, 'model_viewer', 'analysis'),
                    project_res_root=RES_DIR)
                return {'message': result.get('message', 'Analysis finished'),
                        'lines': result.get('lines', [])}
            run_background(task, u'Analysis completed')

        def export_selected():
            destination = tkFileDialog.askdirectory(parent=window, title=u'Choose export folder')
            if not destination:
                return
            def task(model, resources):
                from model_viewer_worker import export_model_resources
                result = export_model_resources(model, resources, self.settings.res_root,
                    TEMP_DIR, destination, project_res_root=RES_DIR)
                return {'message': result.get('message', 'Export finished'),
                        'lines': result.get('lines', [])}
            run_background(task, u'Export completed')

        tree.bind('<<TreeviewSelect>>', show_model)
        button_row = ttk.Frame(outer)
        button_row.pack(fill=tk.X, pady=(6, 0))
        ttk.Button(button_row, text=u'Analyze selected model resources',
                   command=analyze_selected).pack(side=tk.LEFT, padx=3)
        ttk.Button(button_row, text=u'Export selected resources / bundle',
                   command=export_selected).pack(side=tk.LEFT, padx=3)
        status_var = tk.StringVar(value=u'Select a model. Select resource rows to limit analysis/export; no rows means all listed candidates.')
        ttk.Label(button_row, textvariable=status_var).pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        ttk.Button(button_row, text=u'Close', command=window.destroy).pack(side=tk.RIGHT, padx=3)
        set_details([
            u'Select a model from the left.',
            u'Choose one or more resource rows to inspect/export only those resources.',
            u'With no resource rows selected, actions use the full catalog candidate list.',
            u'Analysis is on-demand and isolated under temp/model_viewer/analysis/. It is not part of wotdata.',
            u'Unknown binary fields are retained and labelled UNKNOWN.'
        ])


    def choose_python27(self):
        current = self.python27_var.get().strip()
        initial = os.path.dirname(current) if os.path.isfile(current) else r'C:\Python27'
        selected = tkFileDialog.askopenfilename(
            parent=self.root, title=u'Select Python 2.7 interpreter',
            initialdir=initial,
            filetypes=[(u'Python executable', u'python.exe'), (u'All files', u'*.*')])
        if selected:
            self.python27_var.set(selected)
            self.save_python27_path()

    def save_python27_path(self):
        path = self.python27_var.get().strip().strip('"')
        if not path or not os.path.isfile(path):
            tkMessageBox.showerror(APP_TITLE, u'Select an existing python.exe file.')
            return False
        try:
            check = subprocess.Popen(
                [path, '-c', 'import sys; sys.exit(0 if sys.version_info[:2] == (2, 7) else 2)'],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            output, error_output = check.communicate()
            if check.returncode != 0:
                tkMessageBox.showerror(APP_TITLE,
                    u'The selected interpreter is not Python 2.7. Choose C:\\Python27\\python.exe or another Python 2.7 installation.')
                return False
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE,
                u'Could not verify the selected Python interpreter: %s' % to_unicode(exc))
            return False
        self.settings.python27_path = path
        try:
            self.settings.save()
            config_path = os.path.join(CONFIG_DIR, 'python27_path.txt')
            _atomic_write(config_path, path.encode('utf-8', 'replace'))
            self.status_var.set(u'Python interpreter path saved. Build script will verify that it is Python 2.7.')
            log_message(u'PYTHON27_PATH_SAVED: %s' % path)
            return True
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE, u'Could not save Python path: %s' % to_unicode(exc))
            return False

    def on_client_root_changed(self, *args):
        self.refresh_scan_readiness()

    def _is_valid_res_root(self, path):
        path = _text(path).strip()
        return bool(path and os.path.isdir(path) and
                    os.path.isdir(os.path.join(path, 'packages')) and
                    os.path.basename(os.path.normpath(path)).lower() == 'res')

    def _client_map_matches_selected_root(self):
        selected = self.res_root_var.get().strip()
        manifest_path = os.path.join(CLIENT_MAP_DIR, 'client_map_manifest.json')
        if not self._is_valid_res_root(selected) or not os.path.isfile(manifest_path):
            return False
        if os.path.isfile(os.path.join(CLIENT_MAP_DIR, 'client_map_incomplete.json')):
            return False
        try:
            with open(manifest_path, 'rb') as stream:
                manifest = json.loads(stream.read().decode('utf-8'))
            mapped_root = manifest.get('client_root', '')
            if not manifest.get('complete', False):
                return False
            if int(manifest.get('schema_version', 0) or 0) < 2:
                return False
            if os.path.normcase(os.path.realpath(selected)) != os.path.normcase(os.path.realpath(mapped_root)):
                return False
            map_names = (
                manifest.get('local_maps', [manifest.get('local_map', '')]) +
                manifest.get('virtual_maps', [manifest.get('virtual_map', '')]))
            for name in map_names:
                if not name or os.path.basename(name) != name:
                    return False
                if not os.path.isfile(os.path.join(CLIENT_MAP_DIR, name)):
                    return False
            if not os.path.isfile(os.path.join(CLIENT_MAP_DIR, 'resource_tree.json')):
                return False
            if not os.path.isfile(os.path.join(WOTDATA_DIR, 'FileTypes', 'catalog.json')):
                return False
            return ('local_file_count' in manifest and
                    'virtual_candidate_count' in manifest)
        except Exception:
            return False

    def refresh_scan_readiness(self):
        self.client_map_valid = self._client_map_matches_selected_root()
        res_valid = self._is_valid_res_root(self.res_root_var.get())
        scan_state = (tk.NORMAL if res_valid and not self.client_map_active and
                      not self.resource_export_active and not self.scan_active else tk.DISABLED)
        view_state = (tk.NORMAL if self.client_map_valid and
                      not self.client_map_active and not self.resource_export_active and not self.scan_active
                      else tk.DISABLED)
        if hasattr(self, 'pkg_scan_button'):
            self.pkg_scan_button.configure(state=scan_state)
        if hasattr(self, 'view_res_map_button'):
            self.view_res_map_button.configure(state=view_state)
        if hasattr(self, 'export_scripts_button'):
            export_state = tk.NORMAL if self.client_map_valid and not self.resource_export_active and not self.client_map_active and not self.scan_active else tk.DISABLED
            self.export_scripts_button.configure(state=export_state)
        enabled = (not self.scan_active and not self.client_map_active and
                   not self.resource_export_active and
                   self.wotdata_ready and self.wotdata_store is not None)
        state = tk.NORMAL if enabled else tk.DISABLED
        if hasattr(self, 'scan_button'):
            self.scan_button.configure(state=state)
            self.full_scan_button.configure(state=state)
        if hasattr(self, 'scan_readiness_label'):
            if self.client_map_valid:
                message = u'res resource map: ready'
            elif res_valid:
                message = u'res folder selected; run Scan res to build the resource map'
            else:
                message = u'Select the game res folder (containing packages) to enable Scan res'
            self.scan_readiness_label.configure(text=message)

    def choose_res_folder(self):
        initial = self.res_root_var.get().strip()
        if not os.path.isdir(initial):
            initial = BASE_DIR
        selected = tkFileDialog.askdirectory(
            parent=self.root, title=u'Select World of Tanks res folder',
            initialdir=initial, mustexist=True)
        if selected:
            if not self._is_valid_res_root(selected):
                tkMessageBox.showwarning(
                    APP_TITLE,
                    u'Select the res folder itself. It must contain a packages directory.')
                return
            self.res_root_var.set(selected)
            self.client_root_var.set(os.path.dirname(os.path.normpath(selected)))
            self.settings.client_root = os.path.dirname(os.path.normpath(selected))
            self.settings.res_root = selected
            self.settings.save()
            self.status_var.set(u'Game res source saved. Run Scan res, then export .py/.pyc files into the project res folder.')

    def start_client_map_scan(self):
        if self.client_map_active or self.resource_export_active:
            return
        if scan_client is None or build_file_type_catalog is None or build_resource_tree is None:
            tkMessageBox.showerror(APP_TITLE,
                u'The client map worker could not be loaded:\\n%s' % to_unicode(CLIENT_MAP_IMPORT_ERROR[-1200:]))
            return
        res_root = self.res_root_var.get().strip()
        if not self._is_valid_res_root(res_root):
            tkMessageBox.showerror(
                APP_TITLE,
                u'Select the existing res folder containing the packages directory.')
            return
        game_root = os.path.dirname(os.path.normpath(res_root))
        for label, workspace in (('wotdata', WOTDATA_DIR),
                                 ('TEMP', TEMP_DIR),
                                 ('client maps', CLIENT_MAP_DIR),
                                 ('project res copy', RES_DIR)):
            if _path_is_within(game_root, workspace):
                tkMessageBox.showerror(
                    APP_TITLE,
                    u'Scan blocked: %s is inside the original WoT installation. '
                    u'Move the browser project and its workspaces outside the game folder. '
                    u'The original client must remain read-only.' % label)
                return
        self.settings.res_root = res_root
        self.settings.client_root = os.path.dirname(os.path.normpath(res_root))
        self.client_root_var.set(self.settings.client_root)
        self.settings.save()
        self.client_map_active = True
        self.refresh_scan_readiness()
        self.status_var.set(u'Indexing original res source: loose paths first, then PKG directory tables...')
        self.scan_stage_var.set(u'Scan res')
        self.scan_detail_var.set(
            u'Indexing original res paths and PKG directory tables only. '
            u'Supported resource payloads are copied to project-local res before analysis; the game installation remains read-only.')
        self.scan_progressbar['value'] = 0
        self.client_map_thread = threading.Thread(
            target=self.client_map_worker, args=(res_root,))
        self.client_map_thread.daemon = True
        self.client_map_thread.start()

    def client_map_worker(self, res_root):
        try:
            def progress(completed, total, current, error):
                self.ui_queue.put(('client_map_progress', completed, total, current, error))
            # Scan res is an explicit refresh: always rebuild the source index
            # so client updates and newly added/removed PKG members are visible.
            result = scan_client(res_root, CLIENT_MAP_DIR, progress)
            local_paths = [os.path.join(CLIENT_MAP_DIR, name)
                           for name in result.get('local_maps', [result['local_map']])]
            virtual_paths = [os.path.join(CLIENT_MAP_DIR, name)
                             for name in result.get('virtual_maps', [result['virtual_map']])]
            catalog = build_file_type_catalog(
                local_paths, virtual_paths, os.path.join(WOTDATA_DIR, 'FileTypes'))
            tree = build_resource_tree(
                local_paths, virtual_paths,
                os.path.join(CLIENT_MAP_DIR, 'resource_tree.json'), res_root)
            result['file_type_catalog'] = catalog
            result['logical_file_count'] = tree.get('logical_file_count', 0)
            result['resource_tree'] = 'resource_tree.json'
            self.ui_queue.put(('client_map_finished', result, ''))
        except Exception:
            self.ui_queue.put(('client_map_finished', None, traceback.format_exc()))

    def export_python_scripts(self):
        """Copy .py and .pyc files from selected game res into project-local res/."""
        if self.resource_export_active or self.client_map_active or self.scan_active:
            return
        source_root = self.res_root_var.get().strip()
        destination_root = RES_DIR
        if not self._client_map_matches_selected_root():
            tkMessageBox.showwarning(
                APP_TITLE,
                u'Run Scan res first so the exporter can identify loose and PKG Python scripts.')
            return
        if not os.path.isdir(destination_root):
            os.makedirs(destination_root)
        if os.path.normcase(os.path.realpath(source_root)) == os.path.normcase(os.path.realpath(destination_root)):
            tkMessageBox.showerror(APP_TITLE,
                u'The original game res and project-local res folders must be different.')
            return
        if not tkMessageBox.askyesno(
                APP_TITLE,
                u'Export Python sources and bytecode (.py and .pyc) from the selected game res into:\n%s\n\n'
                u'Existing files with the same relative path will be replaced. '
                u'The original game files remain read-only. Continue?' % destination_root):
            return
        self.resource_export_active = True
        self.refresh_scan_readiness()
        self.status_var.set(u'Exporting Python scripts from game res to project res...')
        self.scan_stage_var.set(u'Export Python scripts')
        self.scan_detail_var.set(u'Copying loose .py/.pyc files and Python members from indexed PKG archives.')
        def worker():
            try:
                from resource_copy_worker import copy_resource_type
                manifest_path = os.path.join(
                    CLIENT_MAP_DIR, 'client_map_manifest.json')
                source_result = copy_resource_type(
                    source_root, CLIENT_MAP_DIR, manifest_path,
                    '.py', destination_root)
                bytecode_result = copy_resource_type(
                    source_root, CLIENT_MAP_DIR, manifest_path,
                    '.pyc', destination_root)
                result = {
                    'extensions': ['.py', '.pyc'],
                    'source': source_result,
                    'bytecode': bytecode_result,
                    'matched': source_result.get('matched', 0) + bytecode_result.get('matched', 0),
                    'copied': source_result.get('copied', 0) + bytecode_result.get('copied', 0),
                    'replaced': source_result.get('replaced', 0) + bytecode_result.get('replaced', 0),
                    'skipped_existing': source_result.get('skipped_existing', 0) + bytecode_result.get('skipped_existing', 0),
                    'errors': source_result.get('errors', 0) + bytecode_result.get('errors', 0),
                    'bytes': source_result.get('bytes', 0) + bytecode_result.get('bytes', 0),
                    'errors_detail': (source_result.get('errors_detail', []) +
                                     bytecode_result.get('errors_detail', []))[:100]
                }
                self.ui_queue.put(('resource_export_finished', result, ''))
            except Exception:
                self.ui_queue.put(('resource_export_finished', None, traceback.format_exc()))
        self.resource_export_thread = threading.Thread(
            target=worker, name='PythonScriptExportWorker')
        self.resource_export_thread.daemon = True
        self.resource_export_thread.start()

    def show_client_maps(self):
        if not self._client_map_matches_selected_root():
            tkMessageBox.showinfo(
                APP_TITLE,
                u'No complete res resource map is available. Select the res folder and click Scan res.')
            self.refresh_scan_readiness()
            return
        if open_resource_map is None:
            tkMessageBox.showerror(
                APP_TITLE,
                u'The Resource Map window could not be loaded:\\n%s' %
                to_unicode(RESOURCE_MAP_VIEWER_IMPORT_ERROR[-1200:]))
            return
        try:
            open_resource_map(
                self.root, CLIENT_MAP_DIR,
                os.path.join(WOTDATA_DIR, 'FileTypes', 'catalog.json'),
                self.res_root_var.get().strip(), os.path.join(BASE_DIR, 'res'))
        except Exception:
            tkMessageBox.showerror(
                APP_TITLE,
                u'Could not open res Resource Map:\\n%s' %
                to_unicode(traceback.format_exc()[-1500:]))

    def connect_repl(self):
        if self.repl_connecting or self.closing:
            return
        if self.scan_active:
            tkMessageBox.showinfo(APP_TITLE,
                u'REPL is being used by the active scan. Stop or finish the scan before reconnecting.')
            return
        try:
            host = self.host_var.get().strip()
            port = int(self.port_var.get())
            if not host:
                raise ValueError('Empty host')
            if port < 1 or port > 65535:
                raise ValueError('Invalid port')
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE, u'Invalid REPL settings:\n%s' % to_unicode(exc))
            return

        self.settings.host = host
        self.settings.port = port
        self.repl_client.set_endpoint(host, port)
        self.repl_connecting = True
        self.repl_status_label.configure(text=u'Connecting...')
        self.connect_button.configure(state=tk.DISABLED)
        worker = threading.Thread(target=self.repl_connect_worker)
        worker.daemon = True
        worker.start()

    def repl_connect_worker(self):
        success, message = self.repl_client.test_connection()
        self.ui_queue.put(('repl_connection', success, message))

    def update_repl_connection_status(self, success, message):
        self.repl_connecting = False
        self.repl_connected = success
        self.connect_button.configure(state=tk.NORMAL)
        if success:
            self.repl_status_label.configure(text=u'Connected')
            self.status_var.set(u'REPL connected: %s' % message)
        else:
            self.repl_status_label.configure(text=u'Disconnected')
            self.status_var.set(u'REPL error: %s' % message)

    def clear_tree(self):
        self.live_progress_items = {}
        self.live_progress_data = {}
        self.live_progress_groups = {}
        for item in self.tree.get_children(''):
            self.tree.delete(item)

        self.tree_items = {}

    def add_tree_item(self, parent, label, kind, data = None):
        item_id = self.tree.insert(parent, tk.END, text=label, open=False)
        self.tree_items[item_id] = {'kind': kind,
         'data': data,
         'label': label}
        return item_id

    def load_tree(self):
        self.clear_tree()
        self.load_wotdata_tree(self.search_var.get().strip())

    def load_wotdata_tree(self, query=''):
        """Build the tree from taxonomy domains/topics, not a flat A-Z module index."""
        root_id = self.add_tree_item(
            '', u'WoT Client Knowledge — Research Explorer',
            'wotdata_root', WOTDATA_DIR)
        live_root = self.add_tree_item(root_id, u'Live Scan Progress',
                                       'live_progress_root', WOTDATA_DIR)
        for group_key, group_label in (
                ('research.phases', u'Research Phases'),
                ('runtime.modules', u'Runtime Modules'),
                ('vfs.directories', u'VFS Directories'),
                ('static.sources', u'Static Python Sources'),
                ('resource.items', u'Decoded Resources')):
            group_id = self.add_tree_item(live_root, group_label + u' (0)',
                                          'live_progress_group', group_key)
            self.live_progress_groups[group_key] = group_id
        self.load_live_progress_events()
        index_path = os.path.join(WOTDATA_DIR, 'index.json')
        try:
            with open(index_path, 'rb') as stream:
                index = json.loads(stream.read().decode('utf-8'))
        except Exception as exc:
            self.add_tree_item(root_id,
                u'[Knowledge index unavailable: %s]' % to_unicode(exc), 'info')
            return
        self.add_tree_item(root_id, u'index.json', 'runtime_file', index_path)
        index_md = os.path.join(WOTDATA_DIR, 'index.md')
        if os.path.isfile(index_md):
            self.add_tree_item(root_id, u'index.md', 'runtime_file', index_md)
        self.research_graph = None
        self.research_graph_levels = {}
        graph_store_path = os.path.join(
            WOTDATA_DIR, '_index', 'research_graph', 'graph_store.json')
        if ResearchGraph is not None and os.path.isfile(graph_store_path):
            try:
                self.research_graph = ResearchGraph(WOTDATA_DIR)
                graph_index_path = os.path.join(
                    WOTDATA_DIR, '_index', 'research_graph', 'graph_index.json')
                try:
                    with open(graph_index_path, 'rb') as graph_stream:
                        graph_index = json.loads(graph_stream.read().decode('utf-8'))
                    if not graph_index.get('layers'):
                        graph_index = self.research_graph.rebuild_layers()
                except Exception:
                    graph_index = self.research_graph.rebuild_layers()
                for layer in graph_index.get('layers', []):
                    try:
                        layer_number = int(layer.get('level', -1))
                        for graph_node in self.research_graph.read_layer(layer):
                            source_id = to_unicode(graph_node.get('source_id'))
                            if source_id:
                                self.research_graph_levels[source_id] = layer_number
                    except Exception:
                        continue
                graph_id = self.add_tree_item(
                    root_id, u'Observed Research Graph — evidence-backed BFS',
                    'research_graph_index', graph_index_path)
                self.tree.insert(graph_id, tk.END, text=u'Expand level by level through observed relationships...')
                self.tree_items[graph_id]['loaded'] = False
            except Exception as exc:
                self.add_tree_item(root_id,
                    u'[Research graph unavailable: %s]' % to_unicode(exc), 'info')
        elif ResearchGraph is not None:
            graph_id = self.add_tree_item(
                root_id, u'Observed Research Graph — not populated yet',
                'info',
                u'Run a REPL Full Scan to build runtime and VFS evidence.')
        taxonomy_index = os.path.join(WOTDATA_DIR, '_index', 'tree.json')
        taxonomy_md = os.path.join(WOTDATA_DIR, '_index', 'tree_overview.md')
        try:
            with open(taxonomy_index, 'rb') as stream:
                taxonomy = json.loads(stream.read().decode('utf-8'))
            taxonomy_root = self.add_tree_item(
                root_id,
                u'Topic index — categories only, not runtime relationships',
                'taxonomy_index', taxonomy_index)
            self.tree_items[taxonomy_root]['loaded'] = True
            if os.path.isfile(taxonomy_md):
                self.add_tree_item(taxonomy_root, u'Research taxonomy overview',
                                   'runtime_file', taxonomy_md)
            for domain in taxonomy.get('domains', []):
                if not isinstance(domain, dict):
                    continue
                domain_id = to_unicode(domain.get('id'))
                topic_count = 0
                for topic in domain.get('topics', []):
                    if not isinstance(topic, dict):
                        continue
                    meta_path = os.path.join(WOTDATA_DIR, domain_id,
                        to_unicode(topic.get('id')), 'topic.json')
                    try:
                        with open(meta_path, 'rb') as meta_stream:
                            meta = json.loads(meta_stream.read().decode('utf-8'))
                        topic_count += int(meta.get('record_count', 0) or 0)
                    except Exception:
                        pass
                label = u'%s (%d records)' % (
                    to_unicode(domain.get('title')), topic_count)
                item_id = self.add_tree_item(taxonomy_root, label,
                    'taxonomy_domain', {
                        'id': domain_id, 'title': domain.get('title'),
                        'topics': domain.get('topics', []),
                        'query': to_unicode(query)})
                self.tree.insert(item_id, tk.END,
                                 text=u'Expand to browse research topics...')
                self.tree_items[item_id]['loaded'] = False
        except Exception as exc:
            self.add_tree_item(root_id,
                u'[Research taxonomy unavailable: %s]' % to_unicode(exc), 'info')

        artifact_root = self.add_tree_item(
            root_id, u'Artifact storage — files and checkpoints, not relationship hierarchy',
            'artifact_storage', WOTDATA_DIR)
        self.tree_items[artifact_root]['loaded'] = True
        system_root = os.path.join(WOTDATA_DIR, '_system')
        if os.path.isdir(system_root):
            self._add_runtime_category(artifact_root, u'Scan State and Checkpoints',
                system_root, u'JSON-only progress, resume state and index-recovery markers.')
        resource_root = os.path.join(WOTDATA_DIR, 'resources')
        if os.path.isdir(resource_root):
            self._add_runtime_category(artifact_root, u'Decoded Resource Artifacts',
                resource_root, u'Saved JSON decodes, decompiled Python and inspected text copied from verified TEMP resources.')
        static_root = os.path.join(WOTDATA_DIR, 'StaticScripts')
        if os.path.isdir(static_root):
            self._add_runtime_category(artifact_root, u'Static Python Script Analysis',
                static_root, u'Canonical static analysis artifacts linked from package and module records.')
        self.tree.item(root_id, open=True)

    def _live_progress_label(self, row, child_count=0):
        status = to_unicode(row.get('status', 'UNKNOWN'))
        name = to_unicode(row.get('name', row.get('node_id', '')))
        suffix = u' (%d)' % child_count if child_count else u''
        return u'[%s] %s%s' % (status, name, suffix)

    def _upsert_live_progress(self, row):
        node_id = to_unicode(row.get('node_id'))
        if not node_id:
            return
        self.live_progress_data[node_id] = row
        parent_key = to_unicode(row.get('parent_id'))
        parent_id = self.live_progress_items.get(parent_key) or self.live_progress_groups.get(parent_key)
        if not parent_id:
            parent_id = self.live_progress_groups.get('research.phases')
        item_id = self.live_progress_items.get(node_id)
        exists = False
        if item_id:
            try:
                self.tree.item(item_id)
                exists = True
            except Exception:
                exists = False
        if exists:
            self.tree.item(item_id, text=self._live_progress_label(row))
            self.tree_items[item_id]['data'] = row
        else:
            item_id = self.add_tree_item(parent_id, self._live_progress_label(row),
                                         'live_progress_node', row)
            self.live_progress_items[node_id] = item_id
        self._refresh_live_progress_parent(parent_key)
        self._refresh_live_progress_parent(node_id)

    def _refresh_live_progress_parent(self, parent_key):
        count = sum(1 for value in self.live_progress_data.values()
                    if to_unicode(value.get('parent_id')) == parent_key)
        if parent_key in self.live_progress_groups:
            group_id = self.live_progress_groups[parent_key]
            group_label = {'research.phases': u'Research Phases',
                           'runtime.modules': u'Runtime Modules',
                           'vfs.directories': u'VFS Directories',
                           'static.sources': u'Static Python Sources',
                           'resource.items': u'Decoded Resources'}.get(parent_key, parent_key)
            self.tree.item(group_id, text=u'%s (%d)' % (group_label, count))
        elif parent_key in self.live_progress_items:
            parent_item = self.live_progress_items[parent_key]
            parent_row = self.live_progress_data.get(parent_key, {})
            self.tree.item(parent_item,
                text=self._live_progress_label(parent_row, count))

    def load_live_progress_events(self):
        if ResearchProgress is None:
            return
        try:
            journal = ResearchProgress(WOTDATA_DIR)
            for row in journal.read_events():
                self._upsert_live_progress(row)
        except Exception:
            pass

    def load_research_graph_roots(self, parent_id):
        """Show source scopes, then expand only relationships observed in evidence."""
        graph = getattr(self, 'research_graph', None)
        if graph is None:
            self.add_tree_item(parent_id, u'Research graph is unavailable.', 'info')
            return
        root_ids = (
            'root:runtime', 'root:vfs', 'root:static',
            'root:resources', 'root:contracts', 'root:api')
        for source_id in root_ids:
            node = graph.nodes.get(graph.node_id(source_id))
            if not node:
                continue
            self._add_research_graph_node(parent_id, node, [], None)
        reachable = set(root_ids)
        queue = list(root_ids)
        cursor = 0
        while cursor < len(queue):
            current = queue[cursor]
            cursor += 1
            for edge in graph.outgoing_edges(current):
                target = edge.get('target_id')
                if target not in reachable:
                    reachable.add(target)
                    queue.append(target)
        orphan_nodes = [
            node for node in graph.nodes.values()
            if node.get('source_id') not in reachable and
               not node.get('source_id', '').startswith('root:')
        ]
        if orphan_nodes:
            orphan_id = self.add_tree_item(
                parent_id,
                u'Unlinked / unresolved nodes (%d)' % len(orphan_nodes),
                'research_graph_orphans',
                {'nodes': orphan_nodes})
            self.tree.insert(orphan_id, tk.END, text=u'Expand...')
            self.tree_items[orphan_id]['loaded'] = False

    def _add_research_graph_node(self, parent_id, node, ancestors, edge):
        source_id = to_unicode(node.get('source_id'))
        name = to_unicode(node.get('name') or source_id)
        kind = to_unicode(node.get('kind') or 'unknown')
        status = to_unicode(node.get('status') or 'UNKNOWN')
        layer = self.research_graph_levels.get(source_id, -1)
        layer_label = (u'Level %d' % layer if layer >= 0
                       else u'Unlinked level')
        outgoing_count = len(self.research_graph.outgoing_edges(source_id))
        label = u'%s [%s | %s | %s]' % (
            layer_label, name, kind, status)
        if edge:
            label = u'%s — %s → %s [%s | %s]' % (
                to_unicode(edge.get('relation_type')),
                name, layer_label, kind, status)
        if outgoing_count:
            label += u' (%d links)' % outgoing_count
        data = {'node': node, 'source_id': source_id,
                'ancestors': list(ancestors), 'edge': edge}
        item_id = self.add_tree_item(
            parent_id, label, 'research_graph_node', data)
        if outgoing_count and source_id not in ancestors:
            self.tree.insert(item_id, tk.END, text=u'Expand observed relationships...')
            self.tree_items[item_id]['loaded'] = False
        return item_id

    def load_research_graph_node(self, parent_id, data):
        graph = getattr(self, 'research_graph', None)
        if graph is None:
            return
        source_id = to_unicode((data or {}).get('source_id'))
        ancestors = list((data or {}).get('ancestors') or [])
        if source_id in ancestors:
            self.add_tree_item(parent_id, u'[Cycle — see the existing node above]',
                               'research_graph_cycle', source_id)
            return
        next_ancestors = ancestors + [source_id]
        edges = graph.outgoing_edges(source_id)
        edges.sort(key=lambda row: (
            to_unicode(row.get('relation_type')).lower(),
            to_unicode(row.get('target_id')).lower(),
            to_unicode(row.get('evidence')).lower()))
        seen = set()
        for edge in edges:
            target_id = to_unicode(edge.get('target_id'))
            key = (target_id, to_unicode(edge.get('relation_type')))
            if key in seen:
                continue
            seen.add(key)
            target_node = graph.nodes.get(graph.node_id(target_id))
            if not target_node:
                continue
            if target_id in next_ancestors:
                cycle_id = self.add_tree_item(
                    parent_id,
                    u'%s → %s [cycle]' % (
                        to_unicode(edge.get('relation_type')),
                        to_unicode(target_node.get('name'))),
                    'research_graph_cycle', target_id)
                continue
            self._add_research_graph_node(
                parent_id, target_node, next_ancestors, edge)

    def load_research_graph_orphans(self, parent_id, data):
        graph = getattr(self, 'research_graph', None)
        if graph is None:
            return
        rows = (data or {}).get('nodes', [])
        rows = sorted(rows, key=lambda row: (
            to_unicode(row.get('source')).lower(),
            to_unicode(row.get('kind')).lower(),
            to_unicode(row.get('name')).lower()))
        for node in rows:
            self._add_research_graph_node(parent_id, node, [], None)

    def show_research_graph_node(self, data):
        graph = getattr(self, 'research_graph', None)
        node = (data or {}).get('node') or {}
        edge = (data or {}).get('edge')
        source_id = to_unicode(node.get('source_id'))
        lines = [
            u'Research graph node', u'=' * 72,
            u'Name: ' + to_unicode(node.get('name')),
            u'ID: ' + source_id,
            u'Kind: ' + to_unicode(node.get('kind')),
            u'Research layer: ' + to_unicode(
                self.research_graph_levels.get(source_id, -1)),
            u'Source: ' + to_unicode(node.get('source')),
            u'Status: ' + to_unicode(node.get('status')),
            u'Updated: ' + to_unicode(node.get('updated_utc')),
            u'', u'Evidence:', to_unicode(node.get('evidence') or u'Not supplied.')
        ]
        if edge:
            lines.extend([
                u'', u'How this node was reached:',
                to_unicode(edge.get('source_id')) + u' —' +
                to_unicode(edge.get('relation_type')) + u'→ ' + source_id,
                u'Edge source: ' + to_unicode(edge.get('source')),
                u'Edge status: ' + to_unicode(edge.get('status')),
                u'Edge evidence: ' + to_unicode(edge.get('evidence'))])
        attributes = node.get('attributes') or {}
        if attributes:
            lines.extend([u'', u'Attributes:',
                to_unicode(json.dumps(attributes, ensure_ascii=False,
                                      indent=2, sort_keys=True))])
        if graph is not None:
            incoming = graph.incoming_edges(source_id)
            outgoing = graph.outgoing_edges(source_id)
            lines.extend([u'', u'Incoming relationships (%d):' % len(incoming)])
            for row in incoming[:100]:
                lines.append(u'- %s — %s (%s)' % (
                    to_unicode(row.get('source_id')),
                    to_unicode(row.get('relation_type')),
                    to_unicode(row.get('evidence'))))
            lines.extend([u'', u'Outgoing relationships (%d):' % len(outgoing)])
            for row in outgoing[:100]:
                lines.append(u'- %s — %s (%s)' % (
                    to_unicode(row.get('relation_type')),
                    to_unicode(row.get('target_id')),
                    to_unicode(row.get('evidence'))))
        self.show_text(u'\n'.join(lines))

    def show_research_graph_index(self):
        path = os.path.join(
            WOTDATA_DIR, '_index', 'research_graph', 'graph_index.json')
        try:
            with open(path, 'rb') as stream:
                index = json.loads(stream.read().decode('utf-8'))
            lines = [
                u'Evidence-backed Research Graph', u'=' * 72,
                u'Nodes: %d' % int(index.get('node_count', 0)),
                u'Active relationships: %d' % int(index.get('edge_count', 0)),
                u'Superseded relationships: %d' % int(index.get('superseded_edge_count', 0)),
                u'Error records: %d' % int(index.get('error_count', 0)),
                u'Unknown / unresolved nodes: %d' % int(index.get('unknown_count', 0)),
                u'Unreachable nodes: %d' % int(index.get('unreachable_node_count', 0)),
                u'Source roots: %d' % int(index.get('root_count', 0)),
                u'Runtime evidence: %s' % to_unicode(index.get('runtime_ingestion', {})),
                u'Static evidence: %s' % to_unicode(index.get('static_ingestion', {})),
                u'', u'Breadth-first layers:']
            for layer in index.get('layers', []):
                lines.append(u'- Level %s: %s nodes' % (
                    to_unicode(layer.get('level')),
                    to_unicode(layer.get('node_count'))))
            lines.extend([u'', to_unicode(index.get('policy', '')),
                u'', u'Only evidence-backed directed relationships create graph edges.'])
            self.show_text(u'\n'.join(lines))
        except Exception:
            self.show_text(u'Research graph index is unavailable: ' +
                           to_unicode(traceback.format_exc()))

    def load_taxonomy_domain(self, parent_id, data):
        """Show permanent topics, including empty topics that remain research targets."""
        domain_id = to_unicode(data.get('id'))
        query = to_unicode(data.get('query', '')).strip().lower()
        for topic in data.get('topics', []):
            if not isinstance(topic, dict):
                continue
            topic_id = to_unicode(topic.get('id'))
            topic_path = os.path.join(WOTDATA_DIR, domain_id, topic_id)
            meta_path = os.path.join(topic_path, 'topic.json')
            count = 0
            shards = []
            try:
                with open(meta_path, 'rb') as stream:
                    meta = json.loads(stream.read().decode('utf-8'))
                count = int(meta.get('record_count', 0) or 0)
                shards = meta.get('jsonl_shards', []) or []
            except Exception:
                pass
            label = u'%s (%d)' % (to_unicode(topic.get('title')), count)
            item_id = self.add_tree_item(parent_id, label, 'taxonomy_topic', {
                'id': topic_id, 'title': topic.get('title'),
                'path': topic_path, 'shards': shards,
                'record_count': count, 'query': query})
            if count or shards:
                self.tree.insert(item_id, tk.END,
                                 text=u'Expand to browse indexed entities...')
                self.tree_items[item_id]['loaded'] = False
            else:
                self.add_tree_item(item_id,
                    u'No records yet — research target, not proof of absence.',
                    'info')

    def _taxonomy_record_parts(self, record):
        """Map a record to semantic type and package/module/resource path."""
        kind = to_unicode(record.get('kind', 'unknown')).lower()
        categories = {
            'runtime_module': u'Runtime modules',
            'static_python_source': u'Python source',
            'static_python_source_manifest': u'Source manifests',
            'resource': u'Resources',
            'vfs_directory': u'VFS directories',
            'unknown_or_failure': u'Unknowns and failures',
            'native_signature_probe': u'Native signature evidence',
            'entity_registry': u'Entity registries'
        }
        category = categories.get(kind,
            kind.replace('_', ' ').title() or u'Other records')
        if kind == 'runtime_module':
            raw = (record.get('name') or record.get('module') or
                   record.get('source_path') or record.get('id') or u'Unknown')
            raw = to_unicode(raw).strip()
            parts = [part for part in raw.split(u'.') if part]
        else:
            raw = (record.get('source_path') or record.get('path') or
                   record.get('name') or record.get('module') or
                   record.get('target') or record.get('entity_name') or
                   record.get('id') or u'Unknown')
            raw = to_unicode(raw).replace(u'\\', u'/').strip()
            parts = [part for part in raw.split(u'/') if part]
            while parts and parts[0].lower() in ('res', 'scripts'):
                parts.pop(0)
            if len(parts) > 1 and parts[0].lower() == 'client':
                parts.pop(0)
        if not parts:
            parts = [to_unicode(record.get('id') or u'Unknown')]
        return category, parts

    def _taxonomy_group_add(self, root, record):
        category, parts = self._taxonomy_record_parts(record)
        node = root.setdefault(category, {
            '_children': {}, '_records': [], '_count': 0})
        node['_count'] += 1
        for part in parts[:-1]:
            node = node['_children'].setdefault(part, {
                '_children': {}, '_records': [], '_count': 0})
            node['_count'] += 1
        leaf = parts[-1]
        leaf_node = node['_children'].setdefault(leaf, {
            '_children': {}, '_records': [], '_count': 0})
        leaf_node['_records'].append(record)
        leaf_node['_count'] += 1
    def _taxonomy_group_add(self, root, record):
        category, parts = self._taxonomy_record_parts(record)
        node = root.setdefault(category, {
            '_children': {}, '_records': [], '_count': 0})
        node['_count'] += 1
        for part in parts[:-1]:
            node = node['_children'].setdefault(part, {
                '_children': {}, '_records': [], '_count': 0})
            node['_count'] += 1
        leaf = parts[-1]
        leaf_node = node['_children'].setdefault(leaf, {
            '_children': {}, '_records': [], '_count': 0})
        leaf_node['_records'].append(record)
        leaf_node['_count'] += 1

    def _taxonomy_group_children(self, parent_id, node):
        """Insert one lazy level so large scans do not flood the Treeview."""
        for name in sorted(node.get('_children', {}).keys(),
                           key=lambda value: value.lower()):
            child = node['_children'][name]
            label = u'%s (%d)' % (to_unicode(name),
                                  int(child.get('_count', 0) or 0))
            item_id = self.add_tree_item(parent_id, label,
                                         'taxonomy_group', child)
            if child.get('_children') or child.get('_records'):
                self.tree.insert(item_id, tk.END, text=u'Expand...')
                self.tree_items[item_id]['loaded'] = False
        for record in node.get('_records', []):
            self._add_taxonomy_record(parent_id, record)

    def _add_taxonomy_record(self, parent_id, record):
        kind = to_unicode(record.get('kind', 'record'))
        name = (record.get('name') or record.get('module') or
                record.get('entity_name') or record.get('target') or
                record.get('path') or record.get('source_path') or
                record.get('id') or u'Unnamed record')
        status = to_unicode(record.get('status') or
            record.get('parse_status') or
            record.get('verification_status') or 'indexed')
        label = u'%s [%s] — %s' % (to_unicode(name), kind, status)
        return self.add_tree_item(parent_id, label,
                                  'taxonomy_record', record)

    def load_taxonomy_topic(self, parent_id, data):
        """Load topic JSONL records and arrange them by kind and path hierarchy."""
        topic_path = data.get('path', '')
        query = to_unicode(data.get('query', '')).strip().lower()
        meta_path = os.path.join(topic_path, 'topic.json')
        try:
            with open(meta_path, 'rb') as stream:
                meta = json.loads(stream.read().decode('utf-8'))
        except Exception as exc:
            self.add_tree_item(parent_id,
                u'[Topic metadata unavailable: %s]' % to_unicode(exc), 'info')
            return
        grouped = {}
        loaded = 0
        malformed = 0
        for shard_name in meta.get('jsonl_shards', []) or []:
            shard_name = to_unicode(shard_name)
            if not shard_name or os.path.basename(shard_name) != shard_name:
                continue
            shard_path = os.path.join(topic_path, shard_name)
            if not os.path.isfile(shard_path):
                continue
            try:
                with open(shard_path, 'rb') as stream:
                    for line in stream:
                        if not line.strip():
                            continue
                        try:
                            record = json.loads(line.decode('utf-8'))
                        except Exception:
                            malformed += 1
                            continue
                        if not isinstance(record, dict):
                            continue
                        if query:
                            searchable = to_unicode(json.dumps(
                                record, ensure_ascii=False)).lower()
                            if query not in searchable:
                                continue
                        self._taxonomy_group_add(grouped, record)
                        loaded += 1
            except Exception:
                malformed += 1
        if not loaded:
            message = (u'No records match: %s' % query if query else
                u'No indexed records. This topic remains a research target.')
            self.add_tree_item(parent_id, message, 'info')
            if malformed:
                self.add_tree_item(parent_id,
                    u'Malformed/unreadable JSONL rows: %d' % malformed, 'info')
            return
        for category in sorted(grouped.keys(),
                               key=lambda value: value.lower()):
            node = grouped[category]
            label = u'%s (%d)' % (category,
                                  int(node.get('_count', 0) or 0))
            item_id = self.add_tree_item(parent_id, label,
                                         'taxonomy_group', node)
            self.tree.insert(item_id, tk.END, text=u'Expand...')
            self.tree_items[item_id]['loaded'] = False
        if malformed:
            self.add_tree_item(parent_id,
                u'Malformed/unreadable JSONL rows: %d' % malformed, 'info')

    def show_taxonomy_record(self, record):
        """Open the canonical artifact referenced by a taxonomy row."""
        record = record if isinstance(record, dict) else {}
        for relative in (record.get('markdown_artifact'),
                         record.get('artifact'),
                         record.get('source_artifact')):
            relative = to_unicode(relative).replace(u'/', os.sep)
            if not relative:
                continue
            path = os.path.normpath(os.path.join(WOTDATA_DIR, relative))
            if _path_is_within(WOTDATA_DIR, path) and os.path.isfile(path):
                self.show_runtime_file(path)
                return
        self.show_text(u'Research index record\n' + u'=' * 70 +
            u'\n\n' + to_unicode(json.dumps(
                record, ensure_ascii=False, indent=2, sort_keys=True)))

    def _runtime_directory_has_files(self, folder_path):
        if not os.path.isdir(folder_path):
            return False
        for _root, _dirs, files in os.walk(folder_path):
            if files:
                return True

        return False

    def _add_runtime_category(self, root_id, title, category_path, description, mode = 'folder'):
        if mode in ('folder', 'runtime_modules'):
            if not self._runtime_directory_has_files(category_path):
                return
            data = {'path': category_path,
             'mode': mode,
             'description': description}
        else:
            if not category_path:
                return
            data = {'files': category_path,
             'mode': mode,
             'description': description}
        item_id = self.add_tree_item(root_id, title, 'runtime_category', data)
        self.tree.insert(item_id, tk.END, text=u'Expand to browse...')
        self.tree_items[item_id]['loaded'] = False

    def load_runtime_folder(self, parent_id, folder_path):
        if not os.path.isdir(folder_path):
            return
        try:
            names = sorted(os.listdir(folder_path), key=lambda value: value.lower())
        except Exception as exc:
            self.add_tree_item(parent_id, u'[Unable to list: %s]' % to_unicode(exc), 'info')
            return

        for name in names:
            path = os.path.join(folder_path, name)
            if os.path.isdir(path):
                if not self._runtime_directory_has_files(path):
                    continue
                item_id = self.add_tree_item(parent_id, name, 'runtime_folder', path)
                self.tree.insert(item_id, tk.END, text=u'Expand...')
                self.tree_items[item_id]['loaded'] = False
            else:
                self.add_tree_item(parent_id, name, 'runtime_file', path)

    def load_runtime_category(self, parent_id, data):
        mode = data.get('mode')
        if mode == 'runtime_modules':
            folder_path = data.get('path', '')
            if os.path.isdir(folder_path):
                try:
                    names = sorted(os.listdir(folder_path), key=lambda value: value.lower())
                except Exception:
                    names = []

                for name in names:
                    path = os.path.join(folder_path, name)
                    if name in ('vfs', 'checkpoints', '_meta'):
                        continue
                    if os.path.isdir(path):
                        if not self._runtime_directory_has_files(path):
                            continue
                        item_id = self.add_tree_item(parent_id, name, 'runtime_folder', path)
                        self.tree.insert(item_id, tk.END, text=u'Expand...')
                        self.tree_items[item_id]['loaded'] = False
                    elif name.lower().endswith('.md'):
                        self.add_tree_item(parent_id, name, 'runtime_file', path)

            return
        if mode == 'files':
            for path in data.get('files', []):
                self.add_tree_item(parent_id, os.path.basename(path), 'runtime_file', path)

            return
        folder_path = data.get('path', '')
        if os.path.isdir(folder_path):
            self.load_runtime_folder(parent_id, folder_path)

    def show_runtime_file(self, path):
        try:
            with open(path, 'rb') as stream:
                raw = stream.read(1048577)
            truncated = len(raw) > 1048576
            if truncated:
                raw = raw[:1048576]
            content = to_unicode(raw)
            if truncated:
                content += u'\n\n[Display truncated at 1 MiB. Open the JSON or Markdown file externally for the complete contents.]'
            self.show_text(u'REPL Research File\n' + u'=' * 70 + u'\n\nPath: %s\n\n%s' % (path, content))
        except Exception:
            self.show_text(u'Could not read research file:\n%s\n\n%s' % (path, to_unicode(traceback.format_exc())))

    def schedule_search(self, event = None):
        if self.search_after_id:
            try:
                self.root.after_cancel(self.search_after_id)
            except Exception:
                pass

        self.search_after_id = self.root.after(450, self.perform_search)

    def perform_search(self):
        self.search_after_id = None
        self.load_tree()

    def on_tree_open(self, event = None):
        item_id = self.tree.focus()
        info = self.tree_items.get(item_id, {})
        if not info or info.get('loaded', True):
            return
        kind = info.get('kind')
        self.tree_items[item_id]['loaded'] = True
        children = self.tree.get_children(item_id)
        for child in children:
            self.tree.delete(child)
        if kind == 'runtime_folder':
            self.load_runtime_folder(item_id, info.get('data'))
        elif kind == 'runtime_category':
            self.load_runtime_category(item_id, info.get('data'))
        elif kind == 'research_graph_index':
            self.load_research_graph_roots(item_id)
        elif kind == 'research_graph_node':
            self.load_research_graph_node(item_id, info.get('data') or {})
        elif kind == 'research_graph_orphans':
            self.load_research_graph_orphans(item_id, info.get('data') or {})
        elif kind in ('live_progress_root', 'live_progress_group'):
            pass
        elif kind == 'taxonomy_index':
            pass
        elif kind == 'artifact_storage':
            pass
        elif kind == 'taxonomy_domain':
            self.load_taxonomy_domain(item_id, info.get('data') or {})
        elif kind == 'taxonomy_topic':
            self.load_taxonomy_topic(item_id, info.get('data') or {})
        elif kind == 'taxonomy_group':
            self._taxonomy_group_children(item_id, info.get('data') or {})

    def show_text(self, text):
        self.content.delete('1.0', tk.END)
        self.content.insert(tk.END, to_unicode(text))

    def on_tree_select(self, event = None):
        selection = self.tree.selection()
        if not selection:
            return
        info = self.tree_items.get(selection[0])
        if not info:
            return
        kind = info.get('kind')
        data = info.get('data')
        if kind == 'runtime_file':
            self.show_runtime_file(data)
        elif kind == 'research_graph_index':
            self.show_research_graph_index()
        elif kind == 'research_graph_node':
            self.show_research_graph_node(data)
        elif kind == 'research_graph_cycle':
            self.show_text(u'Relationship cycle reference: ' + to_unicode(data))
        elif kind == 'taxonomy_index':
            self.show_text(u'Topic index contains predefined navigation categories and record filters. It is not the observed relationship graph.')
        elif kind == 'artifact_storage':
            self.show_text(u'Artifact storage shows saved files, checkpoints and reports. Use the Observed Research Graph to navigate evidence-backed relationships.')
        elif kind == 'live_progress_node':
            row = data or {}
            self.show_text(u'Live research node\n' + u'=' * 60 +
                u'\n\nName: %s\nID: %s\nType: %s\nStatus: %s\nParent: %s\nLevel: %s\nUpdated: %s\n\nDetails:\n%s' % (
                    to_unicode(row.get('name')), to_unicode(row.get('node_id')),
                    to_unicode(row.get('kind')), to_unicode(row.get('status')),
                    to_unicode(row.get('parent_id')), to_unicode(row.get('level')),
                    to_unicode(row.get('updated_utc')),
                    to_unicode(json.dumps(row.get('details', {}), ensure_ascii=False, indent=2))))
        elif kind == 'taxonomy_record':
            self.show_taxonomy_record(data)
        elif kind == 'taxonomy_domain':
            domain_data = data or {}
            self.show_text(u'Research domain: %s\n' %
                to_unicode(domain_data.get('title', domain_data.get('id', u''))) +
                u'=' * 60 + u'\n\nExpand this domain to browse its permanent research topics. Empty topics are coverage targets, not evidence that a feature is absent.')
        elif kind == 'taxonomy_topic':
            topic_data = data or {}
            self.show_text(u'Research topic: %s\n' %
                to_unicode(topic_data.get('title', topic_data.get('id', u''))) +
                u'=' * 60 + u'\n\nIndexed records: %d\n\nRecords are grouped by entity type and then by package, module namespace or resource path. Expand to browse the evidence records.' %
                int(topic_data.get('record_count', 0) or 0))
        elif kind == 'taxonomy_group':
            group_data = data or {}
            self.show_text(u'Research branch\n' + u'=' * 60 +
                u'\n\nRecords below this branch: %d\n\nExpand to browse the next package/path level or individual records.' %
                int(group_data.get('_count', 0) or 0))
        elif kind == 'wotdata_root':
            self.show_runtime_file(os.path.join(WOTDATA_DIR, 'index.md'))
        elif kind == 'runtime_category':
            category_data = data or {}
            description = category_data.get('description', '')
            location = category_data.get('path', '')
            if category_data.get('mode') == 'files':
                count = len(category_data.get('files', []))
            else:
                count = 0
                if os.path.isdir(location):
                    for _folder, _dirs, _files in os.walk(location):
                        count += len(_files)
            self.show_text(u'%s\n' % info.get('label', u'Research Category') +
                u'=' * 60 + u'\n\n' + to_unicode(description) +
                u'\n\nFiles available: %d\n' % count +
                u'Expand this category to browse its contents.')
        elif kind == 'runtime_folder':
            self.show_text(u'Knowledge folder in wotdata')
        elif kind == 'info':
            self.show_text(to_unicode(info.get('label', data or u'')))

    def select_all(self, event = None):
        self.content.tag_add(tk.SEL, '1.0', tk.END)
        self.content.mark_set(tk.INSERT, '1.0')
        self.content.see(tk.INSERT)
        return 'break'

    def copy_content(self, event = None):
        try:
            selected = self.content.get(tk.SEL_FIRST, tk.SEL_LAST)
        except Exception:
            selected = self.content.get('1.0', tk.END)

        self.root.clipboard_clear()
        self.root.clipboard_append(selected)
        return 'break'

    def set_scan_controls(self, active):
        self.scan_active = active
        if active:
            self.full_scan_button.configure(state=tk.DISABLED)
            self.scan_button.configure(state=tk.DISABLED)
            self.stop_button.configure(state=tk.NORMAL)
        else:
            self.stop_button.configure(state=tk.DISABLED)
            self.scan_mode = None
            self.refresh_scan_readiness()
        return

    def start_scan(self, mode = 'incremental'):
        if self.scan_active:
            return
        if mode not in ('full', 'incremental'):
            raise ValueError('Unknown scan mode: %s' % mode)
        if not self.wotdata_ready:
            tkMessageBox.showinfo(APP_TITLE, u'The knowledge store is still being checked or repaired. Try again when initialization finishes.')
            return
        if self.wotdata_store is None:
            tkMessageBox.showerror(APP_TITLE, u'The wotdata knowledge store could not be initialized:\n%s' % self.wotdata_error[-1500:])
            return
        if mode == 'full':
            if not tkMessageBox.askyesno(APP_TITLE,
                    u'Full Scan runs strictly top-down: (1) live Python runtime and native engine APIs, (2) VFS inventory, (3) project-local res\\scripts and remaining Python source, (4) .def/data/resource inspection. Existing knowledge is merged, not erased. For a clean baseline, first clear the old knowledge data while preserving the client res export and the Scan res map. Continue?'):
                return
        try:
            self.settings.host = self.host_var.get().strip()
            self.settings.port = int(self.port_var.get())
            if not self.settings.host or self.settings.port < 1 or self.settings.port > 65535:
                raise ValueError('Invalid REPL endpoint')
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE, u'Invalid REPL settings: %s' % to_unicode(exc))
            return
        if self.client_root_var.get().strip():
            self.settings.client_root = self.client_root_var.get().strip()
        if self.settings.client_root and os.path.isdir(self.settings.client_root):
            for label, workspace in (('wotdata', WOTDATA_DIR),
                                     ('TEMP', TEMP_DIR),
                                     ('client maps', CLIENT_MAP_DIR)):
                if _path_is_within(self.settings.client_root, workspace):
                    tkMessageBox.showerror(APP_TITLE,
                        u'Scan blocked: %s is inside the original WoT client folder. '
                        u'Move the browser project/workspaces outside the game installation '
                        u'before scanning. The client must remain read-only.' % label)
                    return
        if not os.path.isdir(RES_DIR):
            tkMessageBox.showerror(APP_TITLE,
                u'Research source folder is missing: %s\\nExpected the project folder wot_api_browser\\res.' % RES_DIR)
            return
        scripts_root = os.path.join(RES_DIR, 'scripts')
        if not os.path.isdir(scripts_root):
            tkMessageBox.showerror(APP_TITLE,
                u'Project-local scripts folder is missing: %s\\nExport/decompile the client Python scripts into wot_api_browser\\res\\scripts before scanning.' % scripts_root)
            return
        scripts_count = 0
        for current, _dirs, names in os.walk(scripts_root):
            scripts_count += sum(1 for name in names
                                 if name.lower().endswith(('.py', '.pyc')))
        if not scripts_count:
            tkMessageBox.showerror(APP_TITLE,
                u'No decompiled .py/.pyc scripts were found under wot_api_browser\\res\\scripts. The top-down knowledge scan is blocked to avoid creating an incomplete baseline.')
            return
        python_sources = 0
        for current, _dirs, names in os.walk(RES_DIR):
            python_sources += sum(1 for name in names
                                  if name.lower().endswith(('.py', '.pyc', '.pkg')))
        if not python_sources:
            tkMessageBox.showwarning(
                APP_TITLE,
                u'No Python source or bytecode was found in the project-local wot_api_browser\\res folder. '
                u'Select the original Game res folder, run Scan res, then click Export Python to project res.')
            return
        if scan_static_scripts is None:
            tkMessageBox.showerror(APP_TITLE,
                u'Static Python research worker is unavailable. Check include\\static_script_worker.py.')
            return
        self.settings.save()
        self.repl_client.set_endpoint(self.settings.host, self.settings.port)
        self.scan_mode = mode
        self.stop_event.clear()
        self.set_scan_controls(True)
        mode_label = u'Full Scan' if mode == 'full' else u'Scan'
        self.status_var.set(u'Starting %s...' % mode_label)
        self.progress_var.set('')
        self.scan_stage_var.set(u'Preparing top-down runtime and VFS discovery')
        self.scan_detail_var.set(u'Ordered phases: runtime baseline → native engine → VFS → res/scripts Python source → .def contracts and resources. REPL requests remain serialized.')
        self.scan_file_var.set(u'')
        self.scan_metrics_var.set(u'')
        self.scan_progressbar['value'] = 0
        self.static_progressbar['value'] = 0
        self.static_metrics_var.set(u'Static scripts: starting')
        self.scan_thread = threading.Thread(target=self.scan_coordinator, args=(mode,))
        self.scan_thread.daemon = True
        self.scan_thread.start()


    def stop_scan(self):
        if not self.scan_active:
            return
        self.stop_event.set()
        self.status_var.set(u'Stopping. The current operation may finish first.')

    def scan_coordinator(self, mode = 'incremental'):
        """Coordinate read-only REPL discovery and selective local resource processing."""
        force_full = mode == 'full'
        scan_status = 'failed'
        try:
            client_root_guard = self.settings.client_root
            if client_root_guard and os.path.isdir(client_root_guard):
                for label, workspace in (('wotdata', WOTDATA_DIR),
                                         ('TEMP', TEMP_DIR),
                                         ('client maps', CLIENT_MAP_DIR)):
                    if _path_is_within(client_root_guard, workspace):
                        raise RuntimeError('%s is inside the original WoT client folder; refusing to write there.' % label)
            if self.wotdata_store is None:
                raise RuntimeError('wotdata knowledge store is unavailable: ' + self.wotdata_error)
            wotdata_store = self.wotdata_store
            checkpoints = RuntimeCheckpointStore(WOTDATA_DIR)
            error_reporter = KnowledgeErrorReporter(wotdata_store)
            try:
                if initialize_research_plan is not None:
                    initialize_research_plan(WOTDATA_DIR, mode)
                    update_research_phase(WOTDATA_DIR, 'runtime_baseline', 'running',
                                          {'scan_mode': mode})
            except Exception:
                self.ui_queue.put(('log', u'WARNING: top-down research plan could not be initialized: %s' % to_unicode(traceback.format_exc()[-500:])))
            checkpoints.flush('scanning', {'scan_mode': mode,
                'stage': 'runtime_baseline',
                'runtime_repl': True,
                'storage': 'wotdata-json-markdown-jsonl',
                'research_order': 'runtime_native_vfs_then_python_then_resources',
                'full_scan_reexamines_all_project_python': mode == 'full',
                'full_scan_preserves_existing': True})
            checkpoints.write_checkpoint({'status': 'running',
                'stage': 'runtime_baseline', 'scan_mode': mode,
                'source_root': RES_DIR})

            if not self.repl_connected:
                scan_status = 'awaiting_repl'
                checkpoints.write_checkpoint({
                    'status': 'awaiting_repl',
                    'stage': 'runtime_baseline',
                    'scan_mode': mode,
                    'note': 'Top-down research starts with live Python/BigWorld runtime and VFS discovery. Connect to the running client, then press Scan. Lower-level stages have not started.'})
                try:
                    if update_research_phase is not None:
                        update_research_phase(WOTDATA_DIR, 'runtime_baseline',
                            'pending_user_state', {'reason': 'REPL is not connected'})
                except Exception:
                    pass
                self.ui_queue.put(('log',
                    u'Top-down scan is waiting for the live client. Connect through REPL, then press Scan; static scripts and resources will be scanned after runtime/VFS discovery.'))
                return

            checkpoints.write_checkpoint({'status': 'running',
                'stage': 'runtime_baseline', 'scan_mode': mode,
                'research_order': 'runtime_native_vfs_then_python_then_resources'})
            self.ui_queue.put(('scan_status', u'Runtime REPL Research',
                u'Phases 1-3: inspect the live Python runtime, native engine APIs and VFS before lower-level source analysis.',
                0, 0, u'', 0.0, 1, 0))
            research_progress = (ResearchProgress(WOTDATA_DIR, self.ui_queue,
                reset=force_full) if ResearchProgress is not None else None)
            if force_full:
                self.ui_queue.put(('research_reset',))
            if research_progress is not None:
                research_progress.update('phase:runtime_baseline',
                    'Runtime and client baseline', 'research_phase',
                    'research.phases', 'INSPECTING', 0, {'scan_mode': mode})
                for phase_id, phase_name in (
                        ('native_engine', 'Native BigWorld and engine APIs'),
                        ('vfs_inventory', 'Virtual filesystem and archive topology'),
                        ('python_source', 'Python client implementation'),
                        ('network_contracts', 'Entity definitions and network contracts'),
                        ('resource_details', 'Resource formats and dependencies'),
                        ('cross_references', 'Cross-layer architecture and execution flows'),
                        ('api_signatures', 'Symbol-level API and signatures'),
                        ('live_states', 'State-specific live objects'),
                        ('diagnostics_docs', 'Tracebacks, documentation and unresolved questions')):
                    research_progress.update('phase:' + phase_id, phase_name,
                        'research_phase', 'research.phases',
                        'PENDING_USER_STATE' if phase_id == 'live_states' else 'DISCOVERED',
                        0)
            repl_worker = LiveScanner(error_reporter, self.repl_client,
                self.stop_event, self.ui_queue, force_full, wotdata_store,
                self.settings.client_root, research_progress)
            repl_worker.start()
            repl_worker.join()
            if research_progress is not None:
                _runtime_state = research_progress.scope_state('runtime')
                _vfs_state = research_progress.scope_state('vfs')
                if ((_runtime_state and _runtime_state.get('pending')) or
                        (_vfs_state and _vfs_state.get('pending'))):
                    _open = []
                    if _runtime_state and _runtime_state.get('pending'):
                        _open.append('runtime %d' % _runtime_state.get('pending'))
                    if _vfs_state and _vfs_state.get('pending'):
                        _open.append('VFS %d' % _vfs_state.get('pending'))
                    self.ui_queue.put(('log',
                        u'Layer dispatcher paused before Python source: unfinished same-level tasks remain (%s). Scan will resume them before descending.' %
                        to_unicode(', '.join(_open))))
                    checkpoints.write_checkpoint({
                        'status': 'paused', 'stage': 'runtime_vfs_layer_barrier',
                        'scan_mode': mode, 'open_scopes': _open})
                    scan_status = 'paused'
                    return
                terminal_status = 'PARTIAL' if self.stop_event.is_set() else 'INSPECTED'
                phase_details = {'modules': repl_worker.modules_deep_scanned,
                    'vfs_paths': len(repl_worker.vfs_files), 'errors': repl_worker.errors}
                for phase_id, phase_name in (
                        ('runtime_baseline', 'Runtime and client baseline'),
                        ('native_engine', 'Native BigWorld and engine APIs'),
                        ('vfs_inventory', 'Virtual filesystem and archive topology')):
                    research_progress.update('phase:' + phase_id, phase_name,
                        'research_phase', 'research.phases', terminal_status,
                        0, phase_details)
            runtime_phase_status = ('partial' if self.stop_event.is_set() else
                'complete_with_errors' if repl_worker.errors else 'complete')
            try:
                runtime_environment = getattr(repl_worker, 'runtime_environment', {}) or {}
                runtime_version_lines = _text(
                    runtime_environment.get('python_version')).splitlines()
                phase_details = {'loaded_modules': repl_worker.modules_seen,
                    'deep_inspected_modules': repl_worker.modules_deep_scanned,
                    'vfs_paths': len(repl_worker.vfs_files),
                    'runtime_environment_saved': bool(runtime_environment),
                    'python_version': runtime_version_lines[0][:100] if runtime_version_lines else '',
                    'platform': _text(runtime_environment.get('platform')),
                    'errors': repl_worker.errors}
                if update_research_phase is not None:
                    update_research_phase(WOTDATA_DIR, 'runtime_baseline', runtime_phase_status, phase_details)
                    update_research_phase(WOTDATA_DIR, 'native_engine', runtime_phase_status, phase_details)
                    update_research_phase(WOTDATA_DIR, 'vfs_inventory', runtime_phase_status, phase_details)
            except Exception:
                self.ui_queue.put(('log', u'WARNING: research phase status could not be updated: %s' % to_unicode(traceback.format_exc()[-500:])))
            if self.stop_event.is_set():
                scan_status = 'paused'
                checkpoints.write_checkpoint({'status': 'paused', 'stage': 'runtime_baseline',
                    'note': 'Runtime/VFS stage paused. Lower-level source and resource stages were not started.'})
                return

            if repl_worker.client_disconnected:
                self.ui_queue.put(('repl_connection', False, u'REPL transport disconnected; game client was not closed or restarted.'))

            checkpoints.write_checkpoint({'status': 'running',
                'stage': 'python_source', 'scan_mode': mode,
                'source_root': RES_DIR})
            try:
                if update_research_phase is not None:
                    update_research_phase(WOTDATA_DIR, 'python_source', 'running',
                        {'source_root': 'res/scripts', 'scan_root': 'res'})
            except Exception:
                pass
            self.ui_queue.put(('scan_status', u'Python Source Research',
                u'Phase 4: analyze project-local res/scripts first, then remaining Python source and package members.',
                0, 0, u'', 0.0, 1, 0))

            if research_progress is not None:
                research_progress.update('phase:python_source',
                    'Python client implementation', 'research_phase',
                    'research.phases', 'INSPECTING', 0,
                    {'source_root': 'res/scripts'})
            static_worker = StaticScriptScanner(
                RES_DIR, self.stop_event, self.ui_queue, force_full,
                research_progress,
                research_progress.layers if research_progress is not None else None)
            static_worker.start()
            static_worker.join()

            static_errors = 0
            if static_worker.error:
                static_errors += 1
                error_reporter.save_error(
                    'STATIC_SCRIPT_SCAN', RES_DIR, static_worker.error)
                raise RuntimeError('Static Python source analysis did not finish; later research phases were not started.')
            if static_worker.manifest is None:
                raise RuntimeError('Static res research produced no manifest; resource stages were not started.')
            static_counts = static_worker.manifest.get('counts', {})
            if research_progress is not None:
                research_progress.update('phase:python_source',
                    'Python client implementation', 'research_phase',
                    'research.phases',
                    'INSPECTED' if static_worker.manifest.get('complete') else 'PARTIAL',
                    0, static_counts)
            if research_progress is not None:
                research_progress.update('phase:python_source',
                    'Python client implementation', 'research_phase',
                    'research.phases',
                    'INSPECTED' if static_worker.manifest.get('complete') else 'PARTIAL',
                    0, static_counts)
            if int(static_counts.get('errors', 0)):
                static_errors += int(static_counts.get('errors', 0))
            try:
                taxonomy_store = getattr(wotdata_store, 'taxonomy', None)
                if taxonomy_store is not None:
                    taxonomy_store.register_static_manifest(
                        static_worker.manifest, 'StaticScripts/manifest.json')
                    indexed_sources = int(getattr(
                        taxonomy_store, 'last_static_source_index_count', 0) or 0)
                    self.ui_queue.put(('log',
                        u'Python source topic index: added/updated %d canonical records; '
                        u'%d duplicate source representations deduplicated.' % (
                            indexed_sources,
                            int(static_counts.get('deduplicated_sources', 0)))))
                wotdata_store.register_external_source(
                    'static_python_scripts', 'Static Python Scripts',
                    'StaticScripts/manifest.json',
                    'complete' if static_worker.manifest.get('complete') else 'paused',
                    record_count=int(static_counts.get('candidates', 0)),
                    counts=static_counts,
                    description=('Static analysis of .py/.pyc files and Python members of .pkg archives under the '
                                 'project-local wot_api_browser/res tree; source code is never executed.'))
            except Exception:
                static_errors += 1
                error_reporter.save_error(
                    'KNOWLEDGE_INDEX', 'StaticScripts', traceback.format_exc())

            if self.stop_event.is_set() or not static_worker.manifest.get('complete'):
                scan_status = 'paused'
                try:
                    if update_research_phase is not None:
                        update_research_phase(WOTDATA_DIR, 'python_source', 'partial',
                            {'reason': 'Stopped or incomplete source checkpoint'})
                except Exception:
                    pass
                checkpoints.write_checkpoint({'status': 'paused',
                    'stage': 'static_source_analysis', 'scan_mode': mode,
                    'note': 'Python source stage paused; Scan resumes from its source checkpoint. Resource research has not started.'})
                self.ui_queue.put(('log',
                    u'Scan paused during Python source analysis. Completed runtime, source records and checkpoints were preserved; resource research was not started.'))
                return

            try:
                if update_research_phase is not None:
                    update_research_phase(WOTDATA_DIR, 'python_source',
                        'complete_with_errors' if static_errors else 'complete',
                        {'candidates': int(static_counts.get('candidates', 0)),
                         'analyzed': int(static_counts.get('analyzed_this_run', 0)),
                         'skipped': int(static_counts.get('unchanged_or_skipped', 0)),
                         'errors': int(static_counts.get('errors', 0))})
            except Exception:
                pass

            def run_local_resource_research(runtime_resources=None):
                """Decode every supported mapped resource, preserving per-item checkpoints."""
                if run_resource_pipeline is None:
                    self.ui_queue.put(('log', u'Resource research is unavailable: %s' %
                                       to_unicode(RESOURCE_PIPELINE_IMPORT_ERROR[-900:])))
                    return {'status': 'error', 'errors': 1, 'pending': 0}
                res_root = _text(self.settings.res_root).strip()
                if not res_root or not os.path.isdir(res_root):
                    self.ui_queue.put(('log',
                        u'Resource research skipped: select the original Game res source and run Scan res first.'))
                    return None
                manifest_path = os.path.join(
                    CLIENT_MAP_DIR, 'client_map_manifest.json')
                try:
                    with open(manifest_path, 'rb') as manifest_stream:
                        map_manifest = json.loads(
                            manifest_stream.read().decode('utf-8'))
                except Exception:
                    self.ui_queue.put(('log',
                        u'Resource research skipped: no readable client resource map. Run Scan res first.'))
                    return None
                if (int(map_manifest.get('schema_version', 0) or 0) < 2 or
                        not map_manifest.get('complete') or
                        os.path.normcase(os.path.realpath(
                            map_manifest.get('client_root', ''))) !=
                        os.path.normcase(os.path.realpath(res_root))):
                    self.ui_queue.put(('log',
                        u'Resource research skipped: the res map is incomplete or belongs to another installation. Run Scan res again.'))
                    return None
                map_package_errors = len(map_manifest.get('package_errors', []) or [])
                if map_package_errors:
                    self.ui_queue.put(('log',
                        u'Resource map contains %d unreadable PKG archive(s); their members are not included in decoding.' % map_package_errors))
                resource_started = time.time()

                def resource_progress(completed, total, current, detail):
                    if research_progress is not None and current and current != 'Research guidance':
                        resource_path = _text(current).replace('\\', '/')
                        _detail_text = _text(detail)
                        _detail_lower = _detail_text.lower()
                        resource_status = ('DISCOVERED' if detail == '__DISCOVERED__' else
                            'INSPECTING' if detail == '__INSPECTING__' else
                            'ERROR' if _detail_text.startswith('ERROR:') else
                            'PARTIAL' if _detail_text.startswith('__RETRY_PENDING__:') else
                            'UNSUPPORTED' if 'encrypted' in _detail_lower else
                            'UNAVAILABLE' if ('skipped' in _detail_lower or
                                'exceeds the configured' in _detail_lower) else
                            'INSPECTED')
                        _lower_path = resource_path.lower()
                        _ext = os.path.splitext(_lower_path)[1]
                        if (_ext == '.def' or _lower_path.endswith('/entities.xml') or
                                _lower_path == 'entities.xml' or
                                '/entity_defs/' in ('/' + _lower_path.strip('/') + '/')):
                            _dispatch_scope, _dispatch_level = 'contracts', 0
                        elif '/vehicles/' in ('/' + _lower_path.strip('/') + '/') or '/items/' in ('/' + _lower_path.strip('/') + '/'):
                            _dispatch_scope, _dispatch_level = 'resources', 1
                        elif '/maps/' in ('/' + _lower_path.strip('/') + '/') or '/spaces/' in ('/' + _lower_path.strip('/') + '/'):
                            _dispatch_scope, _dispatch_level = 'resources', 2
                        elif _ext in ('.xml', '.xml_processed', '.visual', '.gui', '.json', '.ini', '.txt', '.mfm'):
                            _dispatch_scope, _dispatch_level = 'resources', 3
                        elif _ext in ('.model', '.visual_processed', '.primitives_processed'):
                            _dispatch_scope, _dispatch_level = 'resources', 4
                        elif _ext in ('.dds', '.fx', '.hlsl', '.vsh', '.psh', '.shader'):
                            _dispatch_scope, _dispatch_level = 'resources', 5
                        elif '/gui/' in ('/' + _lower_path.strip('/') + '/'):
                            _dispatch_scope, _dispatch_level = 'resources', 6
                        elif '/sound/' in ('/' + _lower_path.strip('/') + '/') or '/audio/' in ('/' + _lower_path.strip('/') + '/'):
                            _dispatch_scope, _dispatch_level = 'resources', 7
                        elif '/particles/' in ('/' + _lower_path.strip('/') + '/') or '/effects/' in ('/' + _lower_path.strip('/') + '/'):
                            _dispatch_scope, _dispatch_level = 'resources', 8
                        else:
                            _dispatch_scope, _dispatch_level = 'resources', 9
                        research_progress.update('resource.item:' + resource_path,
                            resource_path, 'decoded_resource', 'resource.items',
                            resource_status, _dispatch_level,
                            {'completed': completed, 'total': total,
                             'detail': _text(detail)[:500],
                             'dispatch_scope': _dispatch_scope,
                             'dispatch_level': _dispatch_level})
                    if (detail != '__DISCOVERED__' and
                            (completed == 0 or completed % 10 == 0 or completed >= total)):
                        self.ui_queue.put(('scan_status', u'Resource Research',
                            u'Resources: %d / %d; %s' % (
                                int(completed or 0), int(total or 0),
                                to_unicode(detail or current or '')),
                            int(completed or 0), int(total or 0),
                            to_unicode(current or ''),
                            time.time() - resource_started, 1,
                            1 if detail else 0))

                self.ui_queue.put(('log',
                    u'Resource research: copying supported resources into project-local res, then decoding only those verified copies.'))
                try:
                    result = run_resource_pipeline(
                        res_root, CLIENT_MAP_DIR, TEMP_DIR, WOTDATA_DIR,
                        _INCLUDE_DIR, wotdata_store,
                        self.settings.python27_path,
                        stop_event=self.stop_event,
                        progress_callback=resource_progress,
                        max_items=None,
                        runtime_resources=runtime_resources,
                        project_res_root=RES_DIR,
                        full_scan=force_full,
                        dispatcher=(research_progress.layers
                            if research_progress is not None else None))
                    result['map_package_errors'] = map_package_errors
                    result['warnings'] = int(result.get('warnings', 0)) + map_package_errors
                    if map_package_errors and result.get('status') == 'complete':
                        result['status'] = 'complete_with_warnings'
                    wotdata_store.register_external_source(
                        'resource_pipeline', 'Decoded and inspected resources',
                        '_system/checkpoints/resource_scan.json',
                        result.get('status', 'unknown'),
                        record_count=result.get('total', 0),
                        counts=result,
                        description=('Resumable read-only inspection of every supported '
                                     'loose resource and PKG member from all virtual-map shards.'))
                    if result.get('errors'):
                        error_reporter.save_error(
                            'RESOURCE_PIPELINE', 'resource_scan',
                            json.dumps(result, ensure_ascii=True, sort_keys=True))
                    self.ui_queue.put(('log',
                        u'Resource research %s: processed %d / %d; pending %d; errors %d; warnings %d.' % (
                            to_unicode(result.get('status', 'unknown')),
                            int(result.get('processed', 0)),
                            int(result.get('total', 0)),
                            int(result.get('pending', 0)),
                            int(result.get('errors', 0)),
                            int(result.get('warnings', 0)))))
                    return result
                except Exception:
                    error_text = traceback.format_exc()
                    error_reporter.save_error(
                        'RESOURCE_PIPELINE', 'resource_scan', error_text)
                    self.ui_queue.put(('log',
                        u'Resource research failed; other knowledge remains saved: %s' %
                        to_unicode(error_text[-1200:])))
                    return {'status': 'error', 'errors': 1, 'pending': 0}

            resource_result = None
            if not self.stop_event.is_set():
                if research_progress is not None:
                    for phase_id, phase_name in (
                            ('network_contracts', 'Entity definitions and network contracts'),
                            ('resource_details', 'Resource formats and dependencies')):
                        research_progress.update('phase:' + phase_id, phase_name,
                            'research_phase', 'research.phases', 'INSPECTING', 0)
                resource_result = run_local_resource_research(
                    list(repl_worker.vfs_files))
                if research_progress is not None:
                    research_progress.update('phase:api_signatures',
                        'Symbol-level API and signatures', 'research_phase',
                        'research.phases', 'INSPECTING', 0)
                signature_result = repl_worker.run_safe_signature_probes()
                if research_progress is not None:
                    research_progress.update('phase:api_signatures',
                        'Symbol-level API and signatures', 'research_phase',
                        'research.phases',
                        'PARTIAL' if signature_result.get('skipped') else
                        ('ERROR' if signature_result.get('errors') else 'INSPECTED'),
                        0, signature_result)
                try:
                    if update_research_phase is not None:
                        signature_status = ('blocked' if signature_result.get('skipped') else
                            'complete_with_errors' if signature_result.get('errors') else 'complete')
                        update_research_phase(WOTDATA_DIR, 'api_signatures',
                                              signature_status, signature_result)
                except Exception:
                    pass
                if research_progress is not None:
                    phase_status = ('PARTIAL' if resource_result is None else
                        ('ERROR' if resource_result.get('errors') else
                         'PARTIAL' if resource_result.get('pending') or resource_result.get('warnings') else 'INSPECTED'))
                    for phase_id, phase_name in (
                            ('network_contracts', 'Entity definitions and network contracts'),
                            ('resource_details', 'Resource formats and dependencies')):
                        research_progress.update('phase:' + phase_id, phase_name,
                            'research_phase', 'research.phases', phase_status,
                            0, resource_result or {'reason': 'No complete Scan res map'})
                try:
                    if update_research_phase is not None:
                        if resource_result is None:
                            phase_status = 'skipped'
                            phase_details = {'reason': 'No complete Scan res map was available'}
                        else:
                            phase_status = 'complete_with_errors' if (
                                resource_result.get('errors') or
                                resource_result.get('pending') or
                                resource_result.get('warnings')) else 'complete'
                            phase_details = resource_result
                        update_research_phase(WOTDATA_DIR, 'network_contracts',
                                              phase_status, phase_details)
                        update_research_phase(WOTDATA_DIR, 'resource_details',
                                              phase_status, phase_details)
                        update_research_phase(WOTDATA_DIR, 'cross_references',
                            'running', {'note': 'Evidence-backed runtime, VFS, static-source, contract and resource graph is finalized after all scan stages.'})
                except Exception:
                    self.ui_queue.put(('log', u'WARNING: resource phase status could not be updated: %s' % to_unicode(traceback.format_exc()[-500:])))
            if self.stop_event.is_set():
                scan_status = 'paused'
                checkpoints.write_checkpoint({'status': 'paused', 'stage': 'interrupted',
                    'note': 'Completed REPL observations and wotdata JSON/Markdown/JSONL records are preserved.'})
                self.ui_queue.put(('log', u'Scan paused. Completed observations and knowledge files were preserved.'))
            else:
                resource_errors = int(resource_result.get('errors', 0)) if resource_result else 0
                resource_pending = int(resource_result.get('pending', 0)) if resource_result else 0
                resource_warnings = (int(resource_result.get('warnings', 0))
                                     if resource_result else 1)
                scan_status = 'complete_with_errors' if (
                    repl_worker.errors or static_errors or resource_errors or
                    resource_pending or resource_warnings) else 'complete'
                checkpoints.write_checkpoint({'status': scan_status, 'stage': 'finished',
                    'static_source_analysis': 'complete',
                    'runtime_modules_inspected': repl_worker.modules_deep_scanned,
                    'runtime_vfs_paths': len(repl_worker.vfs_files),
                    'resource_research': resource_result or {'status': 'skipped_no_map'}})
                self.ui_queue.put(('log', u'Research completed. Python files analyzed: %d; runtime modules inspected: %d; VFS paths: %d; resources processed: %d; resource pending: %d; errors: %d.' % (
                    int(static_counts.get('analyzed_this_run', 0)),
                    repl_worker.modules_deep_scanned, len(repl_worker.vfs_files),
                    int(resource_result.get('processed', 0)) if resource_result else 0,
                    resource_pending,
                    repl_worker.errors + static_errors + resource_errors)))
        except Exception:
            error_text = traceback.format_exc()
            log_message(error_text)
            try:
                RuntimeCheckpointStore(WOTDATA_DIR).write_checkpoint({'status': 'error', 'error': error_text[-4000:]})
            except Exception:
                pass
            try:
                if WotDataStore is not None:
                    WotDataStore(WOTDATA_DIR).save_error_record('SCAN_COORDINATOR', 'two_stage_research', error_text)
            except Exception:
                pass
            self.ui_queue.put(('log', u'Research scan failed: %s' % to_unicode(error_text[-1600:])))
        finally:
            if scan_status != 'awaiting_repl' and self.wotdata_store is not None:
                try:
                    self.wotdata_store.flush_index()
                    graph_index = self.wotdata_store.finalize_research_graph()
                    if ResearchProgress is not None:
                        final_progress = ResearchProgress(WOTDATA_DIR, self.ui_queue)
                        final_progress.update('phase:cross_references',
                            'Cross-layer architecture and execution flows',
                            'research_phase', 'research.phases',
                            'PARTIAL' if scan_status == 'paused' else
                            ('ERROR' if scan_status == 'failed' else 'INSPECTED'),
                            0, {'nodes': int(graph_index.get('node_count', 0)) if graph_index else 0,
                                'relationships': int(graph_index.get('edge_count', 0)) if graph_index else 0,
                                'layers': len(graph_index.get('layers', [])) if graph_index else 0})
                        final_progress.flush_layers()
                    if graph_index:
                        self.ui_queue.put(('log',
                            u'Research graph finalized: %d nodes; %d active evidence-backed relationships; %d BFS layers; static sources=%d; static symbols=%d; static links=%d.' % (
                                int(graph_index.get('node_count', 0)),
                                int(graph_index.get('edge_count', 0)),
                                len(graph_index.get('layers', [])),
                                int(graph_index.get('static_ingestion', {}).get('sources', 0)),
                                int(graph_index.get('static_ingestion', {}).get('symbols', 0)),
                                int(graph_index.get('static_ingestion', {}).get('relationships', 0)))))
                    if update_research_phase is not None and scan_status != 'failed':
                        graph_status = ('partial' if scan_status == 'paused' else
                            'complete_with_errors' if scan_status == 'complete_with_errors'
                            else 'complete')
                        update_research_phase(WOTDATA_DIR, 'cross_references',
                            graph_status, {
                                'nodes': int(graph_index.get('node_count', 0)) if graph_index else 0,
                                'active_relationships': int(graph_index.get('edge_count', 0)) if graph_index else 0,
                                'layers': len(graph_index.get('layers', [])) if graph_index else 0,
                                'static_ingestion': graph_index.get('static_ingestion', {}) if graph_index else {}})
                except Exception:
                    self.ui_queue.put(('log',
                        u'WARNING: final research graph build failed: %s' %
                        to_unicode(traceback.format_exc()[-900:])))
            try:
                RuntimeCheckpointStore(WOTDATA_DIR).flush(scan_status, {'last_scan_status': scan_status})
            except Exception:
                pass
            self.ui_queue.put(('scan_finished', scan_status))


    def process_queue(self):
        try:
            while True:
                item = self.ui_queue.get_nowait()
                kind = item[0]
                if kind == 'log':
                    self.status_var.set(to_unicode(item[1]))
                    log_message(item[1])
                elif kind == 'progress':
                    self.progress_var.set('%d / %d' % (item[1], item[2]))
                elif kind == 'scan_status':
                    stage = to_unicode(item[1])
                    detail = to_unicode(item[2])
                    completed = int(item[3] or 0)
                    total = int(item[4] or 0)
                    current_file = to_unicode(item[5])
                    elapsed = float(item[6] or 0.0)
                    workers = int(item[7] or 0)
                    slow_count = int(item[8] or 0)
                    if stage.startswith(u'STATIC:'):
                        if total > 0:
                            percent = min(100.0, completed * 100.0 / total)
                            self.static_progressbar.configure(maximum=100)
                            self.static_progressbar['value'] = percent
                            self.static_metrics_var.set(
                                u'Static scripts: %d / %d (%.1f%%) | Elapsed: %.1f s | Errors: %d' % (
                                    completed, total, percent, elapsed, slow_count))
                        else:
                            self.static_metrics_var.set(u'Static scripts: ' + detail)
                    else:
                        self.scan_stage_var.set(stage)
                        self.scan_detail_var.set(detail)
                        if current_file:
                            self.scan_file_var.set(u'Last file: %s' % current_file)
                        if total > 0:
                            percent = min(100.0, completed * 100.0 / total)
                            self.scan_progressbar.configure(maximum=100)
                            self.scan_progressbar['value'] = percent
                            self.scan_metrics_var.set(u'Progress: %d / %d (%.1f%%) | Elapsed: %.1f s | REPL workers: %d | Errors: %d' % (completed,
                             total, percent, elapsed, workers, slow_count))
                        else:
                            self.scan_metrics_var.set(u'Stage time: %.1f s' % elapsed)
                elif kind == 'research_reset':
                    self.live_progress_items = {}
                    self.live_progress_data = {}
                    for group_key, group_id in self.live_progress_groups.items():
                        for child_id in self.tree.get_children(group_id):
                            self.tree.delete(child_id)
                        group_label = {'research.phases': u'Research Phases',
                            'runtime.modules': u'Runtime Modules',
                            'vfs.directories': u'VFS Directories',
                            'static.sources': u'Static Python Sources',
                            'resource.items': u'Decoded Resources'}.get(group_key, group_key)
                        self.tree.item(group_id, text=group_label + u' (0)')
                elif kind == 'research_node':
                    self._upsert_live_progress(item[1])
                elif kind == 'research_layers':
                    open_layers = []
                    for layer_scope in item[1].get('scopes', []):
                        next_level = layer_scope.get('next_open_level')
                        if next_level is not None:
                            open_layers.append(u'%s L%d' % (
                                to_unicode(layer_scope.get('scope')), int(next_level)))
                    if open_layers:
                        self.scan_detail_var.set(
                            u'Open research layers: ' + u'; '.join(open_layers[:6]))
                    else:
                        self.scan_detail_var.set(u'All currently discovered research layers are settled.')
                elif kind == 'wotdata_ready':
                    self.wotdata_store = item[1]
                    self.wotdata_error = to_unicode(item[2])
                    self.wotdata_ready = True
                    if self.wotdata_store is not None:
                        self.status_var.set(u'Knowledge store ready. Full Scan starts with live runtime/native API and VFS discovery, then analyzes project-local scripts and resources.')
                    else:
                        self.status_var.set(u'Knowledge store maintenance failed: %s' % self.wotdata_error[-300:])
                    self.refresh_scan_readiness()
                    self.load_tree()
                elif kind == 'client_map_progress':
                    completed, total, current, item_error = item[1], item[2], item[3], item[4]
                    percent = (completed * 100.0 / total) if total else 0
                    self.scan_progressbar.configure(maximum=100)
                    self.scan_progressbar['value'] = percent
                    self.scan_file_var.set(u'Package: %s' % to_unicode(current))
                    self.scan_metrics_var.set(u'PKG archives indexed: %d / %d (%.1f%%)' % (completed, total, percent))
                    if item_error:
                        self.scan_detail_var.set(u'Package warning: %s' % to_unicode(item_error))
                elif kind == 'client_map_finished':
                    self.client_map_active = False
                    result, error = item[1], to_unicode(item[2])
                    self.refresh_scan_readiness()
                    if result is not None and result.get('complete'):
                        self.status_var.set(
                            u'Scan res completed: %d physical files, %d package entries, %d logical files.' % (
                                result.get('local_file_count', 0),
                                result.get('virtual_candidate_count', 0),
                                result.get('logical_file_count', 0)))
                        self.scan_stage_var.set(u'Scan res completed')
                        self.scan_detail_var.set(
                            u'res tree and File types catalog saved. Click View res map to open the separate window.')
                        log_message(u'RES_MAP_COMPLETE: local=%d virtual=%d logical=%d packages=%d errors=%d' % (
                            result.get('local_file_count', 0),
                            result.get('virtual_candidate_count', 0),
                            result.get('logical_file_count', 0),
                            result.get('package_count', 0),
                            result.get('package_errors', 0)))
                    else:
                        self.status_var.set(u'Scan res failed or incomplete.')
                        self.scan_stage_var.set(u'Scan res incomplete')
                        self.scan_detail_var.set(error[-1500:] if error else
                            u'Scan was interrupted; View res map remains disabled.')
                        log_message(u'RES_MAP_FAILED_OR_INCOMPLETE: %s' % error)
                        if error:
                            tkMessageBox.showerror(APP_TITLE, u'Scan res failed:\\n%s' % error[-1500:])
                elif kind == 'resource_export_finished':
                    self.resource_export_active = False
                    self.refresh_scan_readiness()
                    result, error = item[1], to_unicode(item[2])
                    if result is not None:
                        self.status_var.set(
                            u'Python source/bytecode export completed: %d copied, %d replaced, %d errors.' % (
                                result.get('copied', 0), result.get('replaced', 0),
                                result.get('errors', 0)))
                        self.scan_stage_var.set(u'Python source/bytecode export completed')
                        self.scan_detail_var.set(
                            u'Project-local res now contains exported .py/.pyc files. Press Scan to analyze them.')
                        log_message(u'PYTHON_SCRIPT_EXPORT: %s' % to_unicode(result))
                        if result.get('errors'):
                            tkMessageBox.showwarning(APP_TITLE,
                                u'Export completed with %d errors. See application.log.' % result.get('errors'))
                    else:
                        self.status_var.set(u'Python script export failed.')
                        self.scan_detail_var.set(error[-1500:])
                        log_message(u'PYTHON_SCRIPT_EXPORT_FAILED: %s' % error)
                        tkMessageBox.showerror(APP_TITLE, u'Python script export failed:\n%s' % error[-1500:])
                elif kind == 'repl_connection':
                    self.update_repl_connection_status(item[1], item[2])
                elif kind == 'scan_finished':
                    self.set_scan_controls(False)
                    final_status = item[1] if len(item) > 1 else 'complete'
                    self.progress_var.set('')
                    if final_status == 'awaiting_repl':
                        self.status_var.set(u'Static Python source/bytecode analysis completed; REPL research is waiting.')
                        self.scan_stage_var.set(u'Static analysis completed')
                        self.scan_detail_var.set(u'Connect to the running WoT client through REPL, then press Scan to continue with runtime research.')
                    elif final_status == 'paused':
                        self.status_var.set(u'Scan paused. Press Scan to continue.')
                        self.scan_stage_var.set(u'Scan paused')
                        self.scan_detail_var.set(u'Completed findings and checkpoints were saved. Scan will resume unfinished work.')
                    elif final_status == 'complete':
                        self.status_var.set(u'Scanning completed.')
                        self.scan_stage_var.set(u'Scanning completed')
                        self.scan_detail_var.set(u'Scan finished. Refreshing the JSON/Markdown/JSONL knowledge tree...')
                    else:
                        self.status_var.set(u'Scan ended: %s' % to_unicode(final_status))
                        self.scan_stage_var.set(u'Scan ended')
                        self.scan_detail_var.set(u'Check the scan log and saved checkpoints before continuing with Scan.')
                    self.load_tree()

        except Queue.Empty:
            pass

        if not self.closing:
            self.root.after(100, self.process_queue)

    def on_close(self):
        if (self.scan_active or self.package_scan_active or
                self.client_map_active or self.resource_export_active):
            if not tkMessageBox.askyesno(APP_TITLE, u'Scanning, package indexing or resource export is still running.\nWait for the current background operation to finish and close the application?'):
                return
            if self.scan_active:
                self.stop_event.set()
            self.closing = True
            self.root.after(200, self.check_shutdown)
            return
        if self.repl_connecting:
            if not tkMessageBox.askyesno(APP_TITLE, u'Connection check is still running.\nClose the application?'):
                return
        self.finish_close()

    def check_shutdown(self):
        scan_running = ((self.scan_thread and self.scan_thread.is_alive()) or
                        (self.package_scan_thread and self.package_scan_thread.is_alive()) or
                        (self.client_map_thread and self.client_map_thread.is_alive()) or
                        (self.resource_export_thread and self.resource_export_thread.is_alive()))
        if scan_running:
            self.root.after(200, self.check_shutdown)
            return
        self.finish_close()

    def finish_close(self):
        try:
            self.settings.host = self.host_var.get()
            self.settings.port = int(self.port_var.get())
            if self.client_root_var.get().strip():
                self.settings.client_root = self.client_root_var.get().strip()
            self.settings.res_root = self.res_root_var.get().strip()
            self.settings.python27_path = self.python27_var.get().strip()
            self.settings.save()
            if self.settings.python27_path and os.path.isfile(self.settings.python27_path):
                _atomic_write(os.path.join(CONFIG_DIR, 'python27_path.txt'),
                              self.settings.python27_path.encode('utf-8', 'replace'))
        except Exception:
            pass

        self.root.destroy()


def main():
    ensure_directories()
    root = tk.Tk()
    app = WoTApiBrowser(root)
    root.mainloop()


if __name__ == '__main__':
    main()