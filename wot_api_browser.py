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
from include.research_workers import LiveScanner
from include.static_research_worker import StaticScriptScanner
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


class WoTApiBrowser(object):

    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry('1450x900')
        ensure_directories()
        log_message(u'APP_START: browser process started; base directory=%s' % BASE_DIR)
        self.settings = Settings()
        self.tree_loading = set()
        self.tree_loaded = False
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
        self.show_text(u'WoT API Browser is ready.\n\nFull Scan inventories the live process/runtime, already-loaded modules and exported names, structural component/entity registries, and VFS directories and file paths. It does not open or read leaf resource files, import unloaded modules, or invoke client functions. The installed game client remains read-only. Use Refresh Tree to load saved knowledge when you choose.')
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
        self.full_scan_button = ttk.Button(top, text=u'Full Scan', command=self.start_scan, state=tk.DISABLED)
        self.full_scan_button.pack(side=tk.LEFT, padx=3)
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
        ttk.Button(second, text=u'Refresh Tree', command=self.load_tree).pack(side=tk.LEFT, padx=5)
        self.scan_readiness_label = ttk.Label(self.root, text=u'Full Scan uses the connected live client; no local resource export is required.')
        self.scan_readiness_label.pack(anchor=tk.W, padx=8, pady=(0, 3))
        scan_status = ttk.LabelFrame(self.root, text=u'Scan Status', padding=6)
        scan_status.pack(fill=tk.X, padx=5, pady=(0, 4))
        ttk.Label(scan_status, textvariable=self.scan_stage_var, font=('TkDefaultFont', 9, 'bold')).pack(anchor=tk.W)
        ttk.Label(scan_status, textvariable=self.scan_detail_var).pack(anchor=tk.W, pady=(2, 0))
        ttk.Label(scan_status, textvariable=self.scan_file_var).pack(anchor=tk.W, pady=(2, 0))
        ttk.Label(scan_status, textvariable=self.scan_metrics_var).pack(anchor=tk.W, pady=(2, 0))
        self.scan_progressbar = ttk.Progressbar(scan_status, orient=tk.HORIZONTAL, mode='determinate', maximum=100)
        self.scan_progressbar.pack(fill=tk.X, pady=(5, 0))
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
        enabled = (not self.scan_active and self.wotdata_ready and
                   self.wotdata_store is not None)
        state = tk.NORMAL if enabled else tk.DISABLED
        if hasattr(self, 'full_scan_button'):
            self.full_scan_button.configure(state=state)
        if hasattr(self, 'scan_readiness_label'):
            self.scan_readiness_label.configure(
                text=u'Full Scan uses the connected live client; leaf resource files are not read.')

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
        self.tree_loaded = False
        self.clear_tree()
        self.load_wotdata_tree(self.search_var.get().strip())
        self.tree_loaded = True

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
                ('architecture.registries', u'Component and Entity Registries'),
                ('vfs.directories', u'VFS Directories'),
                ('vfs.files', u'VFS Files')):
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
            root_id, u'Artifact storage — files and run metadata, not relationship hierarchy',
            'artifact_storage', WOTDATA_DIR)
        self.tree_items[artifact_root]['loaded'] = True
        system_root = os.path.join(WOTDATA_DIR, '_system')
        if os.path.isdir(system_root):
            self._add_runtime_category(artifact_root, u'Run Status and Diagnostics',
                system_root, u'Last-run status and diagnostic metadata; traversal queues are not resumed.')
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
                           'architecture.registries': u'Component and Entity Registries',
                           'vfs.directories': u'VFS Directories',
                           'vfs.files': u'VFS Files'}.get(parent_key, parent_key)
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
        root_ids = ('root:runtime', 'root:contracts', 'root:vfs')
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
        self.status_var.set(u'Click Refresh Tree to apply the current search filter.')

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
            self.show_text(u'Artifact storage shows saved findings, run diagnostics and reports. Use the Observed Research Graph to navigate evidence-backed relationships.')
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
            self.stop_button.configure(state=tk.NORMAL)
        else:
            self.stop_button.configure(state=tk.DISABLED)
            self.scan_mode = None
            try:
                self.scan_progressbar.stop()
                self.scan_progressbar.configure(mode='determinate')
            except Exception:
                pass
            self.refresh_scan_readiness()
        return

    def start_scan(self):
        if self.scan_active:
            return
        if not self.wotdata_ready:
            tkMessageBox.showinfo(APP_TITLE,
                u'The knowledge store is still initializing. Try again when it is ready.')
            return
        if self.wotdata_store is None:
            tkMessageBox.showerror(APP_TITLE,
                u'The wotdata knowledge store is unavailable:\n%s' % self.wotdata_error[-1500:])
            return
        if not self.repl_connected:
            tkMessageBox.showinfo(APP_TITLE,
                u'Connect to the running World of Tanks client through REPL before starting Full Scan.')
            return
        if not tkMessageBox.askyesno(APP_TITLE,
                u'Full Scan inventories the live process/runtime, already-loaded modules and their exported names, the component/entity registries, and VFS directories/file paths. It does not open or read leaf resource files, import unloaded client modules, or invoke arbitrary client functions. Existing knowledge is preserved. For a clean knowledge base, run reset_knowledge_base.py first. Continue?'):
            return
        try:
            self.settings.host = self.host_var.get().strip()
            self.settings.port = int(self.port_var.get())
            if not self.settings.host or self.settings.port < 1 or self.settings.port > 65535:
                raise ValueError('Invalid REPL endpoint')
        except Exception as exc:
            tkMessageBox.showerror(APP_TITLE,
                u'Invalid REPL settings: %s' % to_unicode(exc))
            return
        if self.client_root_var.get().strip():
            self.settings.client_root = self.client_root_var.get().strip()
        if self.settings.client_root and os.path.isdir(self.settings.client_root):
            for label, workspace in (('wotdata', WOTDATA_DIR),
                                     ('TEMP', TEMP_DIR),
                                     ('client maps', CLIENT_MAP_DIR)):
                if _path_is_within(self.settings.client_root, workspace):
                    tkMessageBox.showerror(APP_TITLE,
                        u'Scan blocked: %s is inside the original WoT client folder. The installed client must remain read-only.' % label)
                    return
        self.settings.save()
        self.repl_client.set_endpoint(self.settings.host, self.settings.port)
        self.scan_mode = 'full'
        self.stop_event.clear()
        self.set_scan_controls(True)
        self.status_var.set(u'Starting Full Scan...')
        self.progress_var.set('')
        self.scan_stage_var.set(u'Preparing live architecture inventory')
        self.scan_detail_var.set(
            u'Process/runtime → modules and members → component/entity registries → VFS directories and files. Leaf file contents are not read.')
        self.scan_file_var.set(u'')
        self.scan_metrics_var.set(u'')
        self.scan_progressbar['value'] = 0
        self.scan_progressbar.configure(mode='indeterminate')
        self.scan_progressbar.start(12)
        self.scan_thread = threading.Thread(
            target=self.scan_coordinator, args=())
        self.scan_thread.daemon = True
        self.scan_thread.start()


    def stop_scan(self):
        if not self.scan_active:
            return
        self.stop_event.set()
        self.status_var.set(u'Stopping. The current operation may finish first.')

    def scan_coordinator(self):
        """Run live process/module/registry/VFS inventory only."""
        scan_status = 'failed'
        checkpoints = RuntimeCheckpointStore(WOTDATA_DIR)
        try:
            client_root_guard = self.settings.client_root
            if client_root_guard and os.path.isdir(client_root_guard):
                for label, workspace in (('wotdata', WOTDATA_DIR),
                                         ('TEMP', TEMP_DIR),
                                         ('client maps', CLIENT_MAP_DIR)):
                    if _path_is_within(client_root_guard, workspace):
                        raise RuntimeError(
                            '%s is inside the original WoT client folder; refusing to write there.' % label)
            if self.wotdata_store is None:
                raise RuntimeError('wotdata knowledge store is unavailable: ' + self.wotdata_error)
            if not self.repl_connected:
                scan_status = 'awaiting_repl'
                checkpoints.write_checkpoint({
                    'status': scan_status, 'stage': 'live_architecture_inventory',
                    'scan_mode': 'full',
                    'note': 'Connect to the running WoT client through REPL, then press Full Scan.'})
                self.ui_queue.put(('log',
                    u'Full Scan is waiting for the live client. Connect through REPL, then click Full Scan.'))
                return

            try:
                if initialize_research_plan is not None:
                    initialize_research_plan(WOTDATA_DIR, 'full')
                    if update_research_phase is not None:
                        update_research_phase(WOTDATA_DIR, 'runtime_baseline',
                            'running', {'method': 'read-only live REPL inventory'})
            except Exception:
                self.ui_queue.put(('log',
                    u'WARNING: research plan initialization failed: %s' %
                    to_unicode(traceback.format_exc()[-500:])))

            checkpoints.write_checkpoint({
                'status': 'running', 'stage': 'live_architecture_inventory',
                'scan_mode': 'full',
                'scope': 'process, loaded modules, structural registries, VFS directories and file names only',
                'leaf_file_content_read': False,
                'unloaded_modules_imported': False,
                'arbitrary_client_callables_invoked': False})

            research_progress = (ResearchProgress(
                WOTDATA_DIR, self.ui_queue, reset=True)
                if ResearchProgress is not None else None)
            error_reporter = KnowledgeErrorReporter(self.wotdata_store)
            self.ui_queue.put(('scan_status',
                u'Live Architecture Inventory',
                u'Process/runtime → loaded modules and members → component/entity registries → VFS directories and file names. Leaf file contents are not read.',
                0, 0, u'', 0.0, 1, 0))

            worker = LiveScanner(
                error_reporter, self.repl_client, self.stop_event,
                self.ui_queue, full_scan=True,
                wotdata_store=self.wotdata_store,
                client_root=self.settings.client_root,
                research_progress=research_progress)
            worker.run()

            if self.stop_event.is_set():
                scan_status = 'stopped'
            elif worker.client_disconnected:
                scan_status = 'incomplete'
            elif worker.errors:
                scan_status = 'complete_with_errors'
            else:
                scan_status = 'complete'

            phase_status = ('partial' if scan_status in ('stopped', 'incomplete') else
                'complete_with_errors' if scan_status == 'complete_with_errors'
                else 'complete')
            if update_research_phase is not None:
                for phase_id in ('runtime_baseline', 'native_engine',
                                 'component_registries', 'vfs_inventory'):
                    try:
                        update_research_phase(WOTDATA_DIR, phase_id,
                            phase_status, {
                                'loaded_modules': worker.modules_seen,
                                'inspected_modules': worker.modules_deep_scanned,
                                'vfs_paths': len(worker.vfs_files),
                                'errors': worker.errors})
                    except Exception:
                        pass

            try:
                self.wotdata_store.flush_index()
                graph_index = self.wotdata_store.finalize_research_graph()
            except Exception:
                graph_index = {}
                self.ui_queue.put(('log',
                    u'WARNING: architecture graph finalization failed: %s' %
                    to_unicode(traceback.format_exc()[-700:])))

            checkpoints.write_checkpoint({
                'status': scan_status, 'stage': 'finished',
                'scan_mode': 'full',
                'runtime_modules_discovered': worker.modules_seen,
                'runtime_modules_inspected': worker.modules_deep_scanned,
                'vfs_paths_discovered': len(worker.vfs_files),
                'leaf_file_content_read': False,
                'errors': worker.errors,
                'graph_nodes': int(graph_index.get('node_count', 0) or 0),
                'graph_edges': int(graph_index.get('edge_count', 0) or 0)})
            self.ui_queue.put(('log',
                u'Architecture inventory finished: modules=%d; inspected=%d; VFS files=%d; runtime objects=%d; relationships=%d; errors=%d. Click Refresh Tree to load the saved hierarchy.' % (
                    worker.modules_seen, worker.modules_deep_scanned,
                    len(worker.vfs_files), worker.objects_saved,
                    worker.relationships_saved, worker.errors)))
        except Exception:
            error_text = traceback.format_exc()
            log_message(error_text)
            scan_status = 'failed'
            try:
                checkpoints.write_checkpoint({
                    'status': scan_status, 'stage': 'live_architecture_inventory',
                    'error': error_text[-4000:]})
            except Exception:
                pass
            self.ui_queue.put(('log',
                u'Architecture Full Scan failed: %s' %
                to_unicode(error_text[-1500:])))
        finally:
            try:
                checkpoints.flush(scan_status, {
                    'last_scan_status': scan_status,
                    'scan_scope': 'architecture_and_vfs_names_only'})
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
                            'architecture.registries': u'Component and Entity Registries',
                            'vfs.directories': u'VFS Directories',
                            'vfs.files': u'VFS Files'}.get(group_key, group_key)
                        self.tree.item(group_id, text=group_label + u' (0)')
                elif kind == 'research_node':
                    if self.tree_loaded:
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
                        self.status_var.set(u'Knowledge store ready. Connect to the running client and click Full Scan to inventory its architecture and VFS paths.')
                    else:
                        self.status_var.set(u'Knowledge store maintenance failed: %s' % self.wotdata_error[-300:])
                    self.refresh_scan_readiness()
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
                        self.status_var.set(u'REPL connection required.')
                        self.scan_stage_var.set(u'Waiting for client connection')
                        self.scan_detail_var.set(u'Connect to the running WoT client, then click Full Scan.')
                    elif final_status == 'stopped':
                        self.status_var.set(u'Full Scan stopped.')
                        self.scan_stage_var.set(u'Inventory stopped — incomplete')
                        self.scan_detail_var.set(u'The next Full Scan starts again from the VFS root; no previous traversal is resumed.')
                    elif final_status == 'incomplete':
                        self.status_var.set(u'Full Scan interrupted: REPL disconnected.')
                        self.scan_stage_var.set(u'Inventory incomplete')
                        self.scan_detail_var.set(u'Reconnect to the client and start a new Full Scan. The old traversal is not resumed.')
                    elif final_status == 'complete_with_errors':
                        self.status_var.set(u'Full Scan completed with errors.')
                        self.scan_stage_var.set(u'Completed with coverage gaps')
                        self.scan_detail_var.set(u'Inspect ERROR/PARTIAL nodes in the tree; this is not a fully successful scan.')
                    elif final_status == 'partial':
                        self.status_var.set(u'Full Scan incomplete: some directories were not reached.')
                        self.scan_stage_var.set(u'Inventory incomplete')
                        self.scan_detail_var.set(u'Start a new Full Scan to repeat discovery from the VFS root.')
                    elif final_status == 'complete':
                        self.status_var.set(u'Architecture inventory completed.')
                        self.scan_stage_var.set(u'Full Scan completed')
                        self.scan_detail_var.set(u'Click Refresh Tree to load the saved architecture hierarchy.')
                    else:
                        self.status_var.set(u'Full Scan ended: %s' % to_unicode(final_status))
                        self.scan_stage_var.set(u'Full Scan ended')
                        self.scan_detail_var.set(u'Check the scan log and saved architecture inventory.')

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