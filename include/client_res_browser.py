# -*- coding: utf-8 -*-
from __future__ import print_function

"""Embedded browser for a selected World of Tanks client res directory.

The game res tree is a read-only source. Selected files are exported into the
project's separate res directory, preserving their relative paths.
"""

import json
import os
import threading
import traceback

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
    import tkinter as tk
    from tkinter import ttk, filedialog as tkFileDialog
    from tkinter import messagebox as tkMessageBox

from client_map_worker import (
    scan_client, build_file_type_catalog, build_resource_tree)
from resource_copy_worker import copy_resource_candidate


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


class ClientResBrowserFrame(ttk.LabelFrame):
    """Scan a game res folder, display its file map and export selected files."""

    def __init__(self, parent, map_dir, catalog_dir, destination_root,
                 initial_res_root='', on_root_changed=None):
        ttk.LabelFrame.__init__(
            self, parent, text=u'Client res map / selective export', padding=5)
        self.map_dir = map_dir
        self.catalog_dir = catalog_dir
        self.destination_root = destination_root
        self.on_root_changed = on_root_changed
        self.res_root_var = tk.StringVar(value=initial_res_root or '')
        self.status_var = tk.StringVar(value=u'Select the installed WoT res folder, then click Scan / Refresh.')
        self.progress_var = tk.StringVar(value=u'')
        self.queue = Queue.Queue()
        self.scan_thread = None
        self.export_thread = None
        self.stop_event = threading.Event()
        self.tree_paths = {}
        self.candidates = {}
        self._build()
        self.after(120, self._poll)

    def _build(self):
        path_row = ttk.Frame(self)
        path_row.pack(fill=tk.X, pady=(0, 4))
        ttk.Label(path_row, text=u'Game res:').pack(side=tk.LEFT)
        ttk.Entry(path_row, textvariable=self.res_root_var).pack(
            side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        ttk.Button(path_row, text=u'Browse...', command=self.choose_res).pack(
            side=tk.LEFT, padx=2)
        self.scan_button = ttk.Button(
            path_row, text=u'Scan / Refresh', command=self.start_scan)
        self.scan_button.pack(side=tk.LEFT, padx=2)
        self.stop_button = ttk.Button(
            path_row, text=u'Stop', command=self.stop_scan, state=tk.DISABLED)
        self.stop_button.pack(side=tk.LEFT, padx=2)
        self.export_button = ttk.Button(
            path_row, text=u'Export selected to project res',
            command=self.export_selected, state=tk.DISABLED)
        self.export_button.pack(side=tk.LEFT, padx=2)

        panes = ttk.PanedWindow(self, orient=tk.HORIZONTAL)
        panes.pack(fill=tk.BOTH, expand=True)
        tree_frame = ttk.Frame(panes)
        panes.add(tree_frame, weight=1)
        self.tree = ttk.Treeview(
            tree_frame, show='tree', selectmode='extended', height=7)
        ybar = ttk.Scrollbar(
            tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        xbar = ttk.Scrollbar(
            tree_frame, orient=tk.HORIZONTAL, command=self.tree.xview)
        self.tree.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        self.tree.grid(row=0, column=0, sticky='nsew')
        ybar.grid(row=0, column=1, sticky='ns')
        xbar.grid(row=1, column=0, sticky='ew')
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)
        self.tree.bind('<<TreeviewSelect>>', self._selection_changed)

        details = ttk.Frame(panes, width=245)
        panes.add(details, weight=0)
        ttk.Label(details, text=u'Export destination').pack(anchor=tk.W)
        ttk.Label(
            details, text=self.destination_root, wraplength=230,
            justify=tk.LEFT).pack(fill=tk.X, anchor=tk.W, pady=(2, 8))
        ttk.Label(
            details,
            text=(u'Select one or more files in the map. The original game res '
                  u'is read-only. Existing project files are skipped; the '
                  u'export keeps each file’s relative directory path.'),
            wraplength=230, justify=tk.LEFT).pack(fill=tk.X, anchor=tk.W)
        ttk.Separator(self, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=4)
        ttk.Label(self, textvariable=self.status_var).pack(
            fill=tk.X, anchor=tk.W)
        ttk.Label(self, textvariable=self.progress_var).pack(
            fill=tk.X, anchor=tk.W)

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
                    u'Client res map',
                    u'Select the installed client res folder containing packages.',
                    parent=self)
                return
            self.res_root_var.set(selected)
            if self.on_root_changed is not None:
                self.on_root_changed(selected)

    def _workspace_guard(self, res_root):
        game_root = os.path.dirname(os.path.normpath(res_root))
        workspaces = (
            ('resource map', self.map_dir),
            ('file type catalog', self.catalog_dir),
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
        state = tk.DISABLED if busy else tk.NORMAL
        self.scan_button.configure(state=state)
        self.stop_button.configure(
            state=tk.NORMAL if busy and self.scan_thread and
            self.scan_thread.is_alive() else tk.DISABLED)
        self.export_button.configure(
            state=tk.NORMAL if not busy and self.tree_paths else tk.DISABLED)

    def is_busy(self):
        return bool(
            (self.scan_thread is not None and self.scan_thread.is_alive()) or
            (self.export_thread is not None and self.export_thread.is_alive()))

    def stop_scan(self):
        self.stop_event.set()
        self.status_var.set(u'Stopping client res scan...')

    def start_scan(self):
        if self.is_busy():
            return
        res_root = self.res_root_var.get().strip()
        if not self._valid_res_root(res_root):
            tkMessageBox.showwarning(
                u'Client res map',
                u'Select the installed res folder containing packages first.',
                parent=self)
            return
        try:
            self._workspace_guard(res_root)
        except Exception as exc:
            tkMessageBox.showerror(
                u'Client res map', str(exc), parent=self)
            return
        if self.on_root_changed is not None:
            self.on_root_changed(res_root)
        self.stop_event.clear()
        self._set_busy(True)
        self.progress_var.set(u'')
        self.status_var.set(
            u'Scanning game res: loose files and PKG directory entries...')
        self.scan_thread = threading.Thread(
            target=self._scan_worker, args=(res_root,),
            name='ClientResMapScanner')
        self.scan_thread.daemon = True
        self.scan_thread.start()

    def _scan_worker(self, res_root):
        try:
            def progress(done, total, current, error):
                self.queue.put(('scan_progress', done, total, current, error))

            # An explicit refresh rebuilds the map from the selected source.
            result = scan_client(
                res_root, self.map_dir, progress,
                stop_event=self.stop_event, resume=False)
            if not result.get('complete'):
                self.queue.put(('scan_finished', None,
                                'Scan stopped or incomplete.'))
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
            result['logical_file_count'] = tree.get(
                'logical_file_count', 0)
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

    def _insert_node(self, parent_id, node, prefix):
        if not isinstance(node, dict):
            return
        name = node.get('name', '')
        kind = node.get('kind', 'directory')
        parts = prefix + ([name] if name else [])
        relative = '/'.join(parts)
        if kind == 'directory':
            iid = self.tree.insert(
                parent_id, tk.END, text=u'%s/' % name, open=False)
            for child in node.get('children', []):
                self._insert_node(iid, child, parts)
        else:
            iid = self.tree.insert(parent_id, tk.END, text=name)
            if relative:
                self.tree_paths[iid] = relative

    def _load_map(self, result):
        tree_path = os.path.join(self.map_dir, 'resource_tree.json')
        payload = _read_json(tree_path)
        manifest = _read_json(os.path.join(
            self.map_dir, 'client_map_manifest.json'))
        self.candidates = self._load_candidates(manifest)
        self.tree.delete(*self.tree.get_children(''))
        self.tree_paths = {}
        root_node = payload.get('root', {})
        root_id = self.tree.insert(
            '', tk.END, text=u'%s/' % root_node.get('name', 'res'),
            open=True)
        for child in root_node.get('children', []):
            self._insert_node(root_id, child, [])
        self.tree.item(root_id, open=True)
        self.status_var.set(
            u'Scan complete: %d physical files, %d package entries, '
            u'%d logical files.' % (
                result.get('local_file_count', 0),
                result.get('virtual_candidate_count', 0),
                result.get('logical_file_count', 0)))
        self.progress_var.set(
            u'Map ready. Select files and export them into project res.')

    def _selection_changed(self, event=None):
        selected = self.tree.selection()
        file_count = sum(1 for iid in selected if iid in self.tree_paths)
        self.export_button.configure(
            state=tk.NORMAL if file_count and not self.is_busy()
            else tk.DISABLED)
        self.progress_var.set(
            u'Selected files: %d' % file_count if file_count else u'')

    def export_selected(self):
        if self.is_busy():
            return
        selected_paths = []
        selected_rows = []
        for iid in self.tree.selection():
            relative = self.tree_paths.get(iid)
            if not relative:
                continue
            row = self.candidates.get(relative.lower())
            if row is not None:
                selected_paths.append(relative)
                selected_rows.append(row)
        if not selected_rows:
            tkMessageBox.showinfo(
                u'Resource export', u'Select one or more files in the map.',
                parent=self)
            return
        res_root = self.res_root_var.get().strip()
        try:
            self._workspace_guard(res_root)
        except Exception as exc:
            tkMessageBox.showerror(
                u'Resource export', str(exc), parent=self)
            return
        if not tkMessageBox.askyesno(
                u'Export selected resources',
                u'Export %d selected file(s) into the project res folder?\n\n'
                u'%s\n\nExisting destination files will be skipped, not '
                u'overwritten. The installed game res remains read-only.' %
                (len(selected_rows), self.destination_root), parent=self):
            return
        self._set_busy(True)
        self.progress_var.set(u'')
        self.status_var.set(u'Exporting selected resources...')

        def worker(rows, paths):
            counts = {'copied': 0, 'skipped_existing': 0,
                      'errors': 0, 'bytes': 0}
            errors = []
            try:
                if not os.path.isdir(self.destination_root):
                    os.makedirs(self.destination_root)
                for index, row in enumerate(rows):
                    if self.stop_event.is_set():
                        break
                    relative = paths[index]
                    target = os.path.realpath(os.path.join(
                        self.destination_root, *relative.split('/')))
                    if not _inside(self.destination_root, target):
                        raise ValueError(
                            'Export path escaped project res: ' + relative)
                    if os.path.exists(target):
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
                    self.queue.put((
                        'export_progress', index + 1, len(rows),
                        relative, dict(counts)))
            except Exception:
                errors.append(traceback.format_exc())
                counts['errors'] += 1
            self.queue.put(('export_finished', counts, errors))

        self.stop_event.clear()
        self.export_thread = threading.Thread(
            target=worker, args=(selected_rows, selected_paths),
            name='ClientResExportWorker')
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
                        u'Indexing PKG archives: %d / %d (%.1f%%)' %
                        (done, total, percent))
                    self.progress_var.set(unicode(current) if 'unicode' in globals()
                                          else str(current))
                    if error:
                        self.progress_var.set(u'Warning: %s' % error)
                elif item[0] == 'scan_finished':
                    result, error = item[1], item[2]
                    if result is not None and result.get('complete'):
                        self._load_map(result)
                    else:
                        self.status_var.set(u'Scan failed or incomplete.')
                        self.progress_var.set(error[-1200:] if error else
                                               u'Scan stopped.')
                        if error:
                            tkMessageBox.showerror(
                                u'Client res map', error[-1600:], parent=self)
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
