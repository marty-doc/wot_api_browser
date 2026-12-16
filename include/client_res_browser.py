# -*- coding: utf-8 -*-
from __future__ import print_function

"""WoT client res scanner, file-type viewer and selective exporter.

The installed game res directory is a read-only source. Exports are written
only to the project's separate res directory and never replace existing files.
"""

import filecmp
import hashlib
import json
import os
import re
import shutil
import tempfile
import threading
import time
import traceback
import zipfile
import zlib

try:
    import Queue
except ImportError:
    import queue as Queue

try:
    import Tkinter as tk
    import ttk
    import tkFileDialog
    import tkMessageBox
except ImportError:
    try:
        import tkinter as tk
        from tkinter import ttk, filedialog as tkFileDialog
        from tkinter import messagebox as tkMessageBox
    except ImportError:
        # Permit importing the scanner/export functions in headless test runs.
        class _TkUnavailable(object):
            Toplevel = object
            END = 'end'
            X = 'x'
            Y = 'y'
            BOTH = 'both'
            LEFT = 'left'
            RIGHT = 'right'
            TOP = 'top'
            BOTTOM = 'bottom'
            VERTICAL = 'vertical'
            HORIZONTAL = 'horizontal'
            DISABLED = 'disabled'
            NORMAL = 'normal'

        class _TtkUnavailable(object):
            LabelFrame = object

        tk = _TkUnavailable()
        ttk = _TtkUnavailable()
        tkFileDialog = None
        tkMessageBox = None

from research_exclusions import is_excluded_vfs_path
from app_config import AppConfig


def _inside(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def _safe_relative(value):
    value = value.replace(chr(92), '/').strip('/')
    if (not value or value.startswith('/') or
            (len(value) > 1 and value[1] == ':')):
        raise ValueError('Unsafe resource path: %s' % value)
    parts = value.split('/')
    if any(part in ('', '.', '..') for part in parts):
        raise ValueError('Unsafe resource path: %s' % value)
    return '/'.join(parts)


def _read_json(path):
    stream = open(path, 'rb')
    try:
        return json.loads(stream.read().decode('utf-8'))
    finally:
        stream.close()


def _extension(path):
    value = os.path.splitext(path)[1].lower()
    return value if value else u'(no extension)'


class ClientResViewer(tk.Toplevel):
    """Unified resource map: lazy directory tree and sortable export list."""

    def __init__(self, browser):
        tk.Toplevel.__init__(self, browser.winfo_toplevel())
        self.browser = browser
        self.title(u'View Wot res')
        self.geometry('1180x760')
        self.minsize(760, 440)
        self.type_rows = {}
        self.type_counts = {}
        self.sort_key = 'count'
        self.sort_reverse = True
        self._wheel_remainder = {'tree': 0, 'types': 0}
        self._wheel_bind_tag = 'ClientResViewerWheel_%s' % id(self)
        self.tree_nodes = {}
        self.tree_loaded = set()
        self._build()
        self.refresh_tree()
        self.refresh_types()

    def _build(self):
        outer = ttk.Frame(self, padding=7)
        outer.pack(fill=tk.BOTH, expand=True)
        outer.columnconfigure(0, weight=1)
        outer.rowconfigure(0, weight=1)

        left = ttk.Frame(outer)
        left.grid(row=0, column=0, sticky='nsew')
        right = ttk.Frame(outer, width=390)
        right.grid(row=0, column=2, sticky='ns')
        right.grid_propagate(False)
        ttk.Separator(outer, orient=tk.VERTICAL).grid(
            row=0, column=1, sticky='ns', padx=7)

        ttk.Label(left, text=u'Resource tree').pack(anchor=tk.W, pady=(0, 4))
        tree_frame = ttk.Frame(left)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        self.tree = ttk.Treeview(
            tree_frame, show='tree', selectmode='browse')
        tree_y = ttk.Scrollbar(
            tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        tree_x = ttk.Scrollbar(
            tree_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(
            yscrollcommand=tree_y.set, xscrollcommand=tree_x.set)
        self.tree.grid(row=0, column=0, sticky='nsew')
        tree_y.grid(row=0, column=1, sticky='ns')
        tree_x.grid(row=1, column=0, sticky='ew')
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)
        self.tree.column('#0', width=560, minwidth=260, stretch=False)
        self.tree.bind('<<TreeviewOpen>>', self._tree_opened)
        self.tree.bind('<<TreeviewSelect>>', self._selection_changed)

        ttk.Label(right, text=u'File types').pack(anchor=tk.W, pady=(0, 4))
        header = ttk.Frame(right, padding=(2, 2, 2, 4))
        header.pack(fill=tk.X)
        ttk.Label(header, text=u'Export', width=9,
                  anchor=tk.CENTER).pack(side=tk.LEFT)
        self.file_type_button = ttk.Button(
            header, text=u'File type', width=15,
            command=lambda: self._sort_types('extension'))
        self.file_type_button.pack(side=tk.LEFT, padx=(4, 0))
        self.total_found_button = ttk.Button(
            header, text=u'Total found', width=13,
            command=lambda: self._sort_types('count'))
        self.total_found_button.pack(side=tk.RIGHT, padx=(4, 2))

        body = ttk.Frame(right)
        body.pack(fill=tk.BOTH, expand=True)
        self.canvas = tk.Canvas(
            body, highlightthickness=0, borderwidth=0)
        self.scrollbar = ttk.Scrollbar(
            body, orient=tk.VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.rows_frame = ttk.Frame(self.canvas)
        self.rows_window = self.canvas.create_window(
            (0, 0), window=self.rows_frame, anchor='nw')
        self.rows_frame.bind('<Configure>', self._update_scroll_region)
        self.canvas.bind('<Configure>', self._resize_rows_frame)

        self.viewer_status_var = tk.StringVar(value=u'')
        ttk.Separator(right, orient=tk.HORIZONTAL).pack(
            fill=tk.X, pady=(6, 4))
        ttk.Label(
            right, textvariable=self.viewer_status_var,
            wraplength=370).pack(fill=tk.X, anchor=tk.W)
        bottom = ttk.Frame(outer)
        bottom.grid(row=1, column=0, columnspan=3, sticky='ew', pady=(7, 0))
        ttk.Label(
            bottom, text=u'Export destination: %s' %
            self.browser.destination_root).pack(
                side=tk.LEFT, fill=tk.X, expand=True)
        ttk.Button(
            bottom, text=u'Close', command=self.destroy).pack(side=tk.RIGHT)

        self._install_wheel_bindings(self)

    def _update_scroll_region(self, event=None):
        self.canvas.configure(scrollregion=self.canvas.bbox('all'))

    def _resize_rows_frame(self, event):
        self.canvas.itemconfigure(self.rows_window, width=event.width)

    def _install_wheel_bindings(self, widget):
        if not getattr(self, '_wheel_class_bound', False):
            self.bind_class(
                self._wheel_bind_tag, '<MouseWheel>', self._mouse_wheel)
            self.bind_class(
                self._wheel_bind_tag, '<Button-4>', self._wheel_up)
            self.bind_class(
                self._wheel_bind_tag, '<Button-5>', self._wheel_down)
            self._wheel_class_bound = True
        try:
            tags = list(widget.bindtags())
            if self._wheel_bind_tag not in tags:
                tags.insert(0, self._wheel_bind_tag)
                widget.bindtags(tuple(tags))
            for child in widget.winfo_children():
                self._install_wheel_bindings(child)
        except Exception:
            pass

    def _wheel_target(self, event):
        try:
            x, y = event.x_root, event.y_root
            wx, wy = self.winfo_rootx(), self.winfo_rooty()
            if not (wx <= x < wx + self.winfo_width() and
                    wy <= y < wy + self.winfo_height()):
                return None
            if x < self.canvas.winfo_rootx():
                return 'tree'
            return 'types'
        except Exception:
            return None

    def _scroll_wheel(self, event, direction=None):
        target = self._wheel_target(event)
        if target is None:
            return None
        widget = self.tree if target == 'tree' else self.canvas
        if direction is None:
            delta = getattr(event, 'delta', 0)
            self._wheel_remainder[target] += delta
            steps = int(self._wheel_remainder[target] / 120.0)
            self._wheel_remainder[target] -= steps * 120
            if steps:
                widget.yview_scroll(-steps * 3, 'units')
        else:
            widget.yview_scroll(direction * 3, 'units')
        return 'break'

    def _mouse_wheel(self, event):
        return self._scroll_wheel(event)

    def _wheel_up(self, event):
        return self._scroll_wheel(event, -1)

    def _wheel_down(self, event):
        return self._scroll_wheel(event, 1)

    def refresh_tree(self):
        if not self.winfo_exists():
            return
        for item in self.tree.get_children(''):
            self.tree.delete(item)
        self.tree_nodes = {}
        self.tree_loaded = set()
        path = os.path.join(self.browser.map_dir, 'resource_tree.json')
        if not os.path.isfile(path):
            self.viewer_status_var.set(u'Resource tree is not available.')
            return
        try:
            payload = _read_json(path)
            root_node = payload.get('root', {})
            root_id = self._insert_tree_node('', root_node, '')
            if root_id:
                self.tree.item(root_id, open=True)
                self._populate_tree_node(root_id)
                self.tree.see(root_id)
            self.viewer_status_var.set(
                u'Logical resources: %s' %
                format(payload.get('logical_file_count', 0), ','))
        except Exception as exc:
            self.viewer_status_var.set(u'Could not load resource tree: %s' % exc)

    def _insert_tree_node(self, parent_id, node, parent_path):
        if not isinstance(node, dict):
            return ''
        name = node.get('name', '')
        kind = node.get('kind', 'directory')
        relative = name if not parent_path else parent_path + '/' + name
        label = name + ('/' if kind == 'directory' else '')
        item_id = self.tree.insert(
            parent_id, tk.END, text=label,
            values=(relative, kind), open=False)
        self.tree_nodes[item_id] = node
        if kind == 'directory' and node.get('children'):
            self.tree.insert(item_id, tk.END, text=u'...')
        return item_id

    def _populate_tree_node(self, item_id):
        if item_id in self.tree_loaded:
            return
        node = self.tree_nodes.get(item_id, {})
        if node.get('kind') != 'directory':
            return
        for child in self.tree.get_children(item_id):
            self.tree.delete(child)
        parent_path = self.tree.item(item_id, 'values')
        parent_path = parent_path[0] if parent_path else ''
        children = node.get('children', [])
        children = sorted(
            children,
            key=lambda value: (
                0 if value.get('kind') == 'directory' else 1,
                value.get('name', '').lower()))
        for child in children:
            self._insert_tree_node(item_id, child, parent_path)
        self.tree_loaded.add(item_id)

    def _tree_opened(self, event=None):
        selection = self.tree.selection()
        if selection:
            self._populate_tree_node(selection[0])

    def _selection_changed(self, event=None):
        selection = self.tree.selection()
        if not selection:
            return
        values = self.tree.item(selection[0], 'values')
        if values:
            self.viewer_status_var.set(u'Resource path: %s' % values[0])

    def _sort_types(self, key):
        if self.sort_key == key:
            self.sort_reverse = not self.sort_reverse
        else:
            self.sort_key = key
            self.sort_reverse = (key == 'count')
        self._render_types()

    def _render_types(self):
        if self.sort_key == 'extension':
            ordered = sorted(
                self.type_counts,
                key=lambda value: value.lower(),
                reverse=self.sort_reverse)
            file_arrow = u' ↓' if self.sort_reverse else u' ↑'
            count_arrow = u''
        else:
            ordered = sorted(
                self.type_counts,
                key=lambda value: (self.type_counts[value], value.lower()),
                reverse=self.sort_reverse)
            file_arrow = u''
            count_arrow = u' ↓' if self.sort_reverse else u' ↑'
        self.file_type_button.configure(text=u'File type' + file_arrow)
        self.total_found_button.configure(text=u'Total found' + count_arrow)
        for child in self.rows_frame.winfo_children():
            child.destroy()
        self.type_rows = {}
        for extension in ordered:
            row = ttk.Frame(self.rows_frame, padding=(2, 3))
            row.pack(fill=tk.X)
            ttk.Separator(self.rows_frame, orient=tk.HORIZONTAL).pack(
                fill=tk.X, before=row)
            ttk.Button(
                row, text=u'Export', width=9,
                command=lambda value=extension: self._export_type(value)
            ).pack(side=tk.LEFT)
            ttk.Label(
                row, text=extension, anchor=tk.W
            ).pack(side=tk.LEFT, padx=(8, 4), fill=tk.X, expand=True)
            ttk.Label(
                row, text=u'{:,}'.format(self.type_counts[extension]),
                anchor=tk.E, width=12
            ).pack(side=tk.RIGHT, padx=4)
        if not self.type_counts:
            ttk.Label(
                self.rows_frame, text=u'No indexed file types found.',
                padding=12).pack(fill=tk.X)
        self._update_scroll_region()
        self._install_wheel_bindings(self.rows_frame)

    def refresh_types(self):
        if not self.winfo_exists():
            return
        counts = {}
        for key, record in self.browser.candidates.items():
            path = (record.get('virtual_path') or
                    record.get('source_path') or key)
            path = _safe_relative(path)
            extension = _extension(path)
            if extension == u'.pkg':
                continue
            counts[extension] = counts.get(extension, 0) + 1
        self.type_counts = counts
        self._render_types()

    def _export_type(self, extension):
        if self.browser.is_busy():
            return
        paths = []
        for key, record in self.browser.candidates.items():
            path = (record.get('virtual_path') or
                    record.get('source_path') or key)
            path = _safe_relative(path)
            if _extension(path) == extension:
                paths.append(path)
        self.browser.export_paths(paths, self)


class ClientResBrowserFrame(ttk.LabelFrame):
    """Compact main-GUI controls for scanning and viewing installed WoT res."""

    def __init__(self, parent, config_path, on_root_changed=None):
        ttk.LabelFrame.__init__(
            self, parent, text=u'Wot client res', padding=5)
        self.config = AppConfig(config_path)
        self.config_path = config_path
        self.workspace_root = self.config.get_path(
            'client_res_browser_root', '../client_res_browser')
        self.map_dir = self.config.get_path(
            'client_map_root', os.path.join(self.workspace_root, 'indexes'))
        self.catalog_dir = self.config.get_path(
            'file_type_catalog_root', os.path.join(self.workspace_root, 'file_types'))
        self.logs_dir = self.config.get_path(
            'client_res_logs', os.path.join(self.workspace_root, 'logs'))
        self.temp_dir = self.config.get_path(
            'client_res_temp', os.path.join(self.workspace_root, 'temp'))
        self.destination_root = self.config.get_path('project_res_root')
        if (not self.workspace_root or not self.map_dir or
                not self.catalog_dir or not self.logs_dir or
                not self.temp_dir or not self.destination_root):
            raise ValueError(
                'config.json must define client_res_browser_root and '
                'project_res_root, or their workspace subdirectories.')
        for path in (self.workspace_root, self.map_dir, self.catalog_dir,
                     self.logs_dir, self.temp_dir):
            if not os.path.isdir(path):
                os.makedirs(path)
        self.on_root_changed = on_root_changed
        user_settings = self.config.get_user_settings()
        initial_res_root = user_settings.get('wot_client_res_root', user_settings.get('res_root', ''))
        self.res_root_var = tk.StringVar(value=initial_res_root or '')
        self.status_var = tk.StringVar(
            value=u'Select the installed World of Tanks res folder.')
        self.progress_var = tk.StringVar(value=u'')
        self.queue = Queue.Queue()
        self.scan_thread = None
        self.export_thread = None
        self.stop_event = threading.Event()
        self.candidates = {}
        self.viewer = None
        self._build()
        self.after(120, self._poll)

    def _build(self):
        path_row = ttk.Frame(self)
        path_row.pack(fill=tk.X, pady=(0, 3))
        ttk.Label(path_row, text=u'Wot client res:').pack(side=tk.LEFT)
        self.res_entry = ttk.Entry(
            path_row, textvariable=self.res_root_var)
        self.res_entry.pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.browse_button = ttk.Button(
            path_row, text=u'Browse...', command=self.choose_res)
        self.browse_button.pack(side=tk.LEFT, padx=2)
        self.scan_button = ttk.Button(
            path_row, text=u'Scan Wot res', command=self.start_scan)
        self.scan_button.pack(side=tk.LEFT, padx=2)
        self.view_button = ttk.Button(
            path_row, text=u'View Wot res', command=self.open_viewer,
            state=tk.DISABLED)
        self.view_button.pack(side=tk.LEFT, padx=2)
        ttk.Label(self, textvariable=self.status_var).pack(
            fill=tk.X, anchor=tk.W)
        ttk.Label(self, textvariable=self.progress_var).pack(
            fill=tk.X, anchor=tk.W)

    def _persist_res_root(self, path):
        path = os.path.normpath(os.path.abspath(path))
        self.config.update_user_settings({
            'wot_client_res_root': path,
            'client_root': os.path.dirname(path)
        })
        if self.on_root_changed is not None:
            self.on_root_changed(path)

    def _valid_res_root(self, path):
        path = (path or '').strip()
        return bool(
            path and os.path.isdir(path) and
            os.path.isdir(os.path.join(path, 'packages')) and
            os.path.basename(os.path.normpath(path)).lower() == 'res')

    def choose_res(self):
        initial = self.res_root_var.get().strip()
        if not os.path.isdir(initial):
            initial = os.getcwd()
        selected = tkFileDialog.askdirectory(
            parent=self, title=u'Select World of Tanks res folder',
            initialdir=initial, mustexist=True)
        if selected:
            if not self._valid_res_root(selected):
                tkMessageBox.showwarning(
                    u'Wot client res',
                    u'Select the installed client res folder containing packages.',
                    parent=self)
                return
            self.res_root_var.set(selected)
            self.candidates = {}
            self.view_button.configure(state=tk.DISABLED)
            self._persist_res_root(selected)

    def _workspace_guard(self, res_root):
        game_root = os.path.dirname(os.path.normpath(res_root))
        workspaces = (
            ('client resource browser workspace', self.workspace_root),
            ('resource map', self.map_dir),
            ('file type catalog', self.catalog_dir),
            ('client resource browser logs', self.logs_dir),
            ('client resource browser temp', self.temp_dir),
            ('project res destination', self.destination_root))
        for label, path in workspaces:
            if _inside(game_root, path):
                raise ValueError(
                    '%s is inside the installed game folder. '
                    'Move the browser project outside the game installation '
                    'before scanning or exporting.' % label)
        if (_inside(res_root, self.destination_root) or
                _inside(self.destination_root, res_root)):
            raise ValueError(
                'Project res destination and original game res must be separate.')

    def _set_busy(self, busy):
        """Lock every control in this panel while scanning or exporting."""
        state = tk.DISABLED if busy else tk.NORMAL
        self.res_entry.configure(state=state)
        self.browse_button.configure(state=state)
        self.scan_button.configure(state=state)
        self.view_button.configure(
            state=tk.DISABLED if busy or not self.candidates else tk.NORMAL)

    def is_busy(self):
        return bool(
            (self.scan_thread is not None and self.scan_thread.is_alive()) or
            (self.export_thread is not None and self.export_thread.is_alive()))

    def stop_scan(self):
        self.stop_event.set()
        self.status_var.set(u'Stopping Wot client res operation...')

    def start_scan(self):
        if self.is_busy():
            return
        res_root = self.res_root_var.get().strip()
        if not self._valid_res_root(res_root):
            tkMessageBox.showwarning(
                u'Wot client res',
                u'Select the installed res folder containing packages first.',
                parent=self)
            return
        try:
            self._workspace_guard(res_root)
        except Exception as exc:
            tkMessageBox.showerror(u'Wot client res', str(exc), parent=self)
            return
        self._persist_res_root(res_root)
        self.stop_event.clear()
        self._set_busy(True)
        self.progress_var.set(u'')
        self.status_var.set(
            u'Scanning selected Wot client res: loose files and PKG entries...')
        self.scan_thread = threading.Thread(
            target=self._scan_worker, args=(res_root,),
            name='WotClientResScanner')
        self.scan_thread.daemon = True
        self.scan_thread.start()

    def _scan_worker(self, res_root):
        try:
            def progress(done, total, current, error):
                self.queue.put(('scan_progress', done, total, current, error))

            result = scan_client(
                res_root, self.map_dir, progress,
                stop_event=self.stop_event, resume=False)
            if not result.get('complete'):
                self.queue.put(('scan_finished', None, 'Scan stopped or incomplete.'))
                return
            local_names = result.get(
                'local_maps', [result.get('local_map')])
            virtual_names = result.get(
                'virtual_maps', [result.get('virtual_map')])
            local_paths = [
                os.path.join(self.map_dir, name)
                for name in local_names if name]
            virtual_paths = [
                os.path.join(self.map_dir, name)
                for name in virtual_names if name]
            catalog = build_file_type_catalog(
                local_paths, virtual_paths, self.catalog_dir)
            tree = build_resource_tree(
                local_paths, virtual_paths,
                os.path.join(self.map_dir, 'resource_tree.json'), res_root)
            result['file_type_catalog'] = catalog
            result['logical_file_count'] = tree.get('logical_file_count', 0)
            self.queue.put(('scan_finished', result, ''))
        except Exception:
            self.queue.put(('scan_finished', None, traceback.format_exc()))

    def _load_candidates(self, manifest):
        candidates = {}
        local_names = manifest.get(
            'local_maps', [manifest.get('local_map')])
        virtual_names = manifest.get(
            'virtual_maps', [manifest.get('virtual_map')])
        for name in local_names:
            if not name:
                continue
            path = os.path.join(self.map_dir, name)
            with open(path, 'rb') as stream:
                for raw in stream:
                    if not raw.strip():
                        continue
                    row = json.loads(raw.decode('utf-8'))
                    relative = _safe_relative(row.get('path', ''))
                    # The archive is a container, not a selectable resource.
                    if _extension(relative) == u'.pkg':
                        continue
                    row['source_type'] = 'local'
                    row['source_path'] = relative
                    row['virtual_path'] = relative
                    candidates.setdefault(relative.lower(), row)
        for name in virtual_names:
            if not name:
                continue
            path = os.path.join(self.map_dir, name)
            with open(path, 'rb') as stream:
                for raw in stream:
                    if not raw.strip():
                        continue
                    row = json.loads(raw.decode('utf-8'))
                    if row.get('source_type') != 'package':
                        continue
                    relative = _safe_relative(
                        row.get('member_path') or row.get('virtual_path') or '')
                    row['virtual_path'] = relative
                    candidates.setdefault(relative.lower(), row)
        return candidates

    def _load_map(self, result):
        manifest = _read_json(os.path.join(
            self.map_dir, 'client_map_manifest.json'))
        self.candidates = self._load_candidates(manifest)
        self.status_var.set(
            u'Wot client res scan complete: %d loose files, '
            u'%d PKG entries, %d logical files, %d file types.' % (
                result.get('local_file_count', 0),
                result.get('virtual_candidate_count', 0),
                result.get('logical_file_count', 0),
                len(result.get('file_type_catalog', {}).get('extensions', []))))
        self.progress_var.set(
            u'Open View Wot res to browse files by type and export selected resources.')
        self.view_button.configure(state=tk.NORMAL if self.candidates else tk.DISABLED)
        if self.viewer is not None:
            try:
                if self.viewer.winfo_exists():
                    self.viewer.refresh_types()
                    self.viewer.refresh_tree()
            except Exception:
                self.viewer = None

    def open_viewer(self):
        if not self.candidates:
            tkMessageBox.showinfo(
                u'View Wot res',
                u'Run Scan Wot res first to create the resource map.',
                parent=self)
            return
        try:
            if self.viewer is not None and self.viewer.winfo_exists():
                self.viewer.deiconify()
                self.viewer.lift()
                self.viewer.refresh_types()
                self.viewer.refresh_files()
                return
        except Exception:
            self.viewer = None
        self.viewer = ClientResViewer(self)

    def export_paths(self, paths, parent=None):
        if self.is_busy():
            return
        unique = []
        rows = []
        seen = set()
        for value in paths:
            relative = _safe_relative(value)
            key = relative.lower()
            if key in seen:
                continue
            seen.add(key)
            row = self.candidates.get(key)
            if row is not None:
                unique.append(relative)
                rows.append(row)
        if not rows:
            tkMessageBox.showinfo(
                u'Resource export', u'Select one or more files first.',
                parent=parent or self)
            return
        res_root = self.res_root_var.get().strip()
        if not self._valid_res_root(res_root):
            tkMessageBox.showerror(
                u'Resource export', u'The selected Wot client res folder is invalid.',
                parent=parent or self)
            return
        try:
            self._workspace_guard(res_root)
        except Exception as exc:
            tkMessageBox.showerror(
                u'Resource export', str(exc), parent=parent or self)
            return
        if not tkMessageBox.askyesno(
                u'Export selected resources',
                u'Export %d selected file(s) into the project res folder?\n\n'
                u'%s\n\nExisting destination files will be skipped, not '
                u'overwritten. The installed game res remains read-only.' %
                (len(rows), self.destination_root), parent=parent or self):
            return
        self._set_busy(True)
        self.status_var.set(u'Exporting selected Wot client resources...')
        self.progress_var.set(u'')

        def worker(export_rows, export_paths):
            counts = {'copied': 0, 'skipped_existing': 0,
                      'errors': 0, 'bytes': 0}
            errors = []
            try:
                if not os.path.isdir(self.destination_root):
                    os.makedirs(self.destination_root)
                for index, row in enumerate(export_rows):
                    if self.stop_event.is_set():
                        break
                    relative = export_paths[index]
                    target = os.path.realpath(os.path.join(
                        self.destination_root, *relative.split('/')))
                    if not _inside(self.destination_root, target):
                        raise ValueError(
                            'Export path escaped project res: ' + relative)
                    # Never replace files already present in project res.
                    if os.path.lexists(target):
                        counts['skipped_existing'] += 1
                    else:
                        result = copy_resource_candidate(
                            res_root, row, self.destination_root,
                            stop_event=self.stop_event)
                        status = result.get('status')
                        if status == 'copied':
                            counts['copied'] += 1
                            counts['bytes'] += result.get('bytes', 0)
                        elif status in ('skipped_existing',
                                        'skipped_size_limit',
                                        'skipped_encrypted'):
                            counts['skipped_existing'] += 1
                        elif status == 'stopped':
                            break
                        elif status == 'replaced':
                            # Defensive accounting; a race must not be treated
                            # as a successful non-destructive export.
                            counts['errors'] += 1
                            errors.append(
                                'Destination changed during export: ' + relative)
                    self.queue.put((
                        'export_progress', index + 1, len(export_rows),
                        relative, dict(counts)))
            except Exception:
                errors.append(traceback.format_exc())
                counts['errors'] += 1
            self.queue.put(('export_finished', counts, errors))

        self.stop_event.clear()
        self.export_thread = threading.Thread(
            target=worker, args=(rows, unique), name='WotClientResExport')
        self.export_thread.daemon = True
        self.export_thread.start()

    def _poll(self):
        try:
            while True:
                item = self.queue.get_nowait()
                if item[0] == 'scan_progress':
                    _kind, done, total, current, error = item
                    percent = done * 100.0 / total if total else 0
                    self.status_var.set(
                        u'Scanning Wot res packages: %d / %d (%.1f%%)' %
                        (done, total, percent))
                    self.progress_var.set(str(current))
                    if error:
                        self.progress_var.set(u'Warning: %s' % error)
                elif item[0] == 'scan_finished':
                    result, error = item[1], item[2]
                    if result is not None and result.get('complete'):
                        self._load_map(result)
                    else:
                        self.status_var.set(u'Wot client res scan failed or incomplete.')
                        self.progress_var.set(error[-1200:] if error else u'Scan stopped.')
                        if error:
                            tkMessageBox.showerror(
                                u'Wot client res', error[-1600:], parent=self)
                    self._set_busy(False)
                elif item[0] == 'export_progress':
                    _kind, done, total, current, counts = item
                    self.status_var.set(
                        u'Exporting %d / %d: %s' % (done, total, current))
                    self.progress_var.set(
                        u'Copied: %d   Existing skipped: %d   Errors: %d' %
                        (counts['copied'], counts['skipped_existing'],
                         counts['errors']))
                elif item[0] == 'export_finished':
                    counts, errors = item[1], item[2]
                    self._set_busy(False)
                    self.status_var.set(
                        u'Export finished: %d copied, %d existing skipped, '
                        u'%d errors.' % (
                            counts['copied'], counts['skipped_existing'],
                            counts['errors']))
                    self.progress_var.set(
                        u'Written: %.2f MB' %
                        (counts['bytes'] / (1024.0 * 1024.0)))
                    if self.viewer is not None:
                        try:
                            self.viewer.refresh_types()
                        except Exception:
                            pass
                    if errors:
                        tkMessageBox.showerror(
                            u'Resource export', errors[0][-1600:], parent=self)
        except Queue.Empty:
            pass
        try:
            if self.winfo_exists():
                self.after(120, self._poll)
        except Exception:
            pass


# ---------------------------------------------------------------------------
# Integrated client resource map/scanner implementation (formerly worker).
# ---------------------------------------------------------------------------


def _text(value):
    try:
        if isinstance(value, bytes):
            return value.decode('utf-8', 'replace')
        return value
    except Exception:
        return str(value)

def _map_safe_relative(value):
    value = _text(value).replace(chr(92), '/').strip('/')
    if not value or value.startswith('/') or re.match(r'^[A-Za-z]:', value):
        raise ValueError('Unsafe relative path: %s' % value)
    parts = value.split('/')
    if any(part in ('', '.', '..') for part in parts):
        raise ValueError('Unsafe relative path: %s' % value)
    return '/'.join(parts)

def _map_inside(root, path):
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
        stream.write(',"schema_version":2}')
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
        self.current_size = 0
        if not self.names:
            raise ValueError('At least one JSONL shard name is required')
        self._open_last('ab' if resume else 'wb')

    def _open_last(self, mode):
        path = os.path.join(self.output_dir, self.building_names[-1])
        self.current_size = (os.path.getsize(path)
                             if mode == 'ab' and os.path.isfile(path) else 0)
        self.stream = open(path, mode)

    def write(self, record):
        payload = json.dumps(
            record, ensure_ascii=True, sort_keys=True,
            separators=(',', ':')).encode('utf-8') + b'\n'
        if (self.current_size and
                self.current_size + len(payload) > MAX_JSONL_SHARD_BYTES):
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
        self.current_size += len(payload)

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
            found.append(path)
    found.sort(key=lambda item: item.lower())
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
    if _map_inside(client_root, output_dir):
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
                                member = _map_safe_relative(info.filename)
                            except ValueError:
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
            'schema_version': 2,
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
        relative = _map_safe_relative(relative_path)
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
    # A lone dotfile has its own extension-like category; dotfiles with a
    # second suffix (for example .config.json) use the actual final suffix.
    if name.startswith('.') and len(name) > 1 and name.count('.') == 1:
        return name.lower()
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
    relative = _map_safe_relative(relative_path)
    source = os.path.realpath(os.path.join(client_root, *relative.split('/')))
    if not _map_inside(client_root, source) or not os.path.isfile(source):
        raise IOError('Local resource is missing or outside the client root.')
    temp_root = os.path.realpath(os.path.abspath(temp_root))
    target = os.path.realpath(os.path.join(temp_root, 'local', *relative.split('/')))
    if not _map_inside(temp_root, target):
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
    package_relative = _map_safe_relative(package_relative_path)
    member = _map_safe_relative(member_path)
    package_path = os.path.realpath(os.path.join(client_root, *package_relative.split('/')))
    if not _map_inside(client_root, package_path) or not os.path.isfile(package_path):
        raise IOError('Package is missing or outside the client root.')
    temp_root = os.path.realpath(os.path.abspath(temp_root))
    safe_package_name = re.sub(r'[^A-Za-z0-9_.-]', '_', os.path.basename(package_path))
    package_key = hashlib.sha1(package_relative.encode('utf-8')).hexdigest()[:12]
    target = os.path.realpath(os.path.join(temp_root, 'package', package_key + '_' + safe_package_name,
                                           *member.split('/')))
    if not _map_inside(temp_root, target):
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
    if not _map_inside(temp_root, target) or target == temp_root:
        raise ValueError('Refusing to delete a path outside TEMP.')
    if os.path.isfile(target):
        os.remove(target)
    return True


# ---------------------------------------------------------------------------
# Integrated safe resource export implementation (formerly worker).
# ---------------------------------------------------------------------------


def _copy_safe_relative(value):
    value = value.replace('\\', '/').strip('/')
    if not value or value.startswith('/') or (len(value) > 1 and value[1] == ':'):
        raise ValueError('Unsafe resource path: %s' % value)
    parts = value.split('/')
    if any(part in ('', '.', '..') for part in parts):
        raise ValueError('Unsafe resource path: %s' % value)
    return '/'.join(parts)

def _copy_inside(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)

def _copy_extension(path):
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

class _CopyStopped(Exception):
    pass

def copy_resource_candidate(res_root, row, destination_root,
                            max_bytes=None, stop_event=None):
    """Copy one mapped resource into project res and verify it before use."""
    res_root = os.path.realpath(os.path.abspath(res_root))
    destination_root = os.path.realpath(os.path.abspath(destination_root))
    if not os.path.isdir(res_root):
        raise IOError('Original res folder does not exist: %s' % res_root)
    if _copy_inside(res_root, destination_root) or _copy_inside(destination_root, res_root):
        raise ValueError('Destination res folder must be separate from the original game res folder.')
    source_type = (row.get('source_type') or '').lower()
    relative = _copy_safe_relative(row.get('virtual_path') or
                              row.get('member_path') or
                              row.get('source_path') or '')
    if is_excluded_vfs_path(relative):
        raise ValueError('Excluded client modification resource: ' + relative)
    if source_type == 'package':
        member = _copy_safe_relative(row.get('member_path') or relative)
        package_relative = _copy_safe_relative(row.get('package_path') or '')
        package_path = os.path.realpath(os.path.join(
            res_root, *package_relative.split('/')))
        if not _copy_inside(res_root, package_path) or not os.path.isfile(package_path):
            raise IOError('PKG archive is missing or outside res: ' + package_relative)
        archive = zipfile.ZipFile(package_path, 'r')
        try:
            info = archive.getinfo(member)
            if info.flag_bits & 1:
                archive.close()
                return {'status': 'skipped_encrypted', 'path': relative,
                        'size': int(info.file_size), 'bytes': 0}
            size = int(info.file_size)
            expected_crc = int(info.CRC) & 0xffffffff
        except Exception:
            archive.close()
            raise
    else:
        source_path = os.path.realpath(os.path.join(
            res_root, *relative.split('/')))
        if not _copy_inside(res_root, source_path) or not os.path.isfile(source_path):
            raise IOError('Loose resource is missing or outside res: ' + relative)
        size = os.path.getsize(source_path)
        expected_crc = None
        archive = None
        info = None

    if max_bytes is not None and size > int(max_bytes):
        if archive is not None:
            archive.close()
        return {'status': 'skipped_size_limit', 'path': relative,
                'size': size, 'bytes': 0}
    if stop_event is not None and stop_event.is_set():
        if archive is not None:
            archive.close()
        return {'status': 'stopped', 'path': relative, 'size': size, 'bytes': 0}

    target = os.path.realpath(os.path.join(
        destination_root, *relative.split('/')))
    if not _copy_inside(destination_root, target):
        if archive is not None:
            archive.close()
        raise ValueError('Destination path escaped project res: ' + relative)
    # Selective client-res export is additive: never replace an existing
    # project resource, even if its contents differ from the game copy.
    if os.path.lexists(target):
        if archive is not None:
            archive.close()
        return {'status': 'skipped_existing', 'path': relative,
                'size': size, 'bytes': 0}
    parent = os.path.dirname(target)
    if not os.path.isdir(parent):
        os.makedirs(parent)

    if os.path.isfile(target) and os.path.getsize(target) == size:
        if archive is None:
            try:
                if filecmp.cmp(source_path, target, shallow=False):
                    return {'status': 'skipped_existing', 'path': relative,
                            'size': size, 'bytes': 0}
            except Exception:
                pass
        else:
            target_crc = 0
            with open(target, 'rb') as target_stream:
                while True:
                    if stop_event is not None and stop_event.is_set():
                        archive.close()
                        return {'status': 'stopped', 'path': relative,
                                'size': size, 'bytes': 0}
                    chunk = target_stream.read(1024 * 1024)
                    if not chunk:
                        break
                    target_crc = zlib.crc32(chunk, target_crc)
            if (target_crc & 0xffffffff) == expected_crc:
                archive.close()
                return {'status': 'skipped_existing', 'path': relative,
                        'size': size, 'bytes': 0}

    descriptor, temp_path = tempfile.mkstemp(
        prefix='.resource_copy_', dir=parent)
    os.close(descriptor)
    copied = 0
    crc = 0
    try:
        output = open(temp_path, 'wb')
        try:
            if archive is None:
                source = open(source_path, 'rb')
                try:
                    while True:
                        if stop_event is not None and stop_event.is_set():
                            raise _CopyStopped()
                        chunk = source.read(1024 * 1024)
                        if not chunk:
                            break
                        output.write(chunk)
                        copied += len(chunk)
                finally:
                    source.close()
            else:
                source = archive.open(info, 'r')
                try:
                    while True:
                        if stop_event is not None and stop_event.is_set():
                            raise _CopyStopped()
                        chunk = source.read(1024 * 1024)
                        if not chunk:
                            break
                        output.write(chunk)
                        copied += len(chunk)
                        crc = zlib.crc32(chunk, crc)
                finally:
                    source.close()
            output.flush()
        finally:
            output.close()
        if copied != size:
            raise IOError('Copied resource size verification failed: ' + relative)
        if archive is not None and (crc & 0xffffffff) != expected_crc:
            raise IOError('PKG member failed size/CRC verification: ' + relative)
        replaced = _install_replacement(temp_path, target)
        temp_path = None
        return {'status': 'replaced' if replaced else 'copied',
                'path': relative, 'size': size, 'bytes': copied}
    except _CopyStopped:
        return {'status': 'stopped', 'path': relative,
                'size': size, 'bytes': copied}
    finally:
        if archive is not None:
            archive.close()
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)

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
    if _copy_inside(res_root, destination_root) or _copy_inside(destination_root, res_root):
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
        relative = _copy_safe_relative(relative)
        key = relative.lower()
        if key in seen or _copy_extension(relative) != wanted:
            return
        seen.add(key)
        counts['matched'] += 1
        source = os.path.realpath(os.path.join(res_root, *relative.split('/')))
        if not _copy_inside(res_root, source) or not os.path.isfile(source):
            raise IOError('Loose resource is missing or outside res: %s' % relative)
        target = os.path.realpath(os.path.join(destination_root, *relative.split('/')))
        if not _copy_inside(destination_root, target):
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
                if relative and _copy_extension(relative) == wanted:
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
                if not member or _copy_extension(member) != wanted:
                    continue
                try:
                    member = _copy_safe_relative(member)
                    key = member.lower()
                    if key in seen:
                        continue
                    seen.add(key)
                    counts['matched'] += 1
                    package_relative = _copy_safe_relative(record.get('package_path', ''))
                    package_path = os.path.realpath(os.path.join(
                        res_root, *package_relative.split('/')))
                    if not _copy_inside(res_root, package_path) or not os.path.isfile(package_path):
                        raise IOError('PKG archive is missing or outside res.')
                    target = os.path.realpath(os.path.join(
                        destination_root, *member.split('/')))
                    if not _copy_inside(destination_root, target):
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

