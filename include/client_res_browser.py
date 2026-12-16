# -*- coding: utf-8 -*-
from __future__ import print_function

"""WoT client res scanner, file-type viewer and selective exporter.

The installed game res directory is a read-only source. Exports are written
only to the project's separate res directory and never replace existing files.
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
    """Separate file-type-oriented view over the completed client res map."""

    def __init__(self, browser):
        tk.Toplevel.__init__(self, browser.winfo_toplevel())
        self.browser = browser
        self.title(u'View Wot res')
        self.geometry('1050x650')
        self.minsize(760, 420)
        self.type_var = tk.StringVar(value=u'All file types')
        self.filter_var = tk.StringVar(value=u'')
        self.count_var = tk.StringVar(value=u'')
        self._build()
        self.refresh_types()
        self.refresh_files()

    def _build(self):
        top = ttk.Frame(self, padding=6)
        top.pack(fill=tk.X)
        ttk.Label(top, text=u'File type:').pack(side=tk.LEFT)
        self.type_box = ttk.Combobox(
            top, textvariable=self.type_var, state='readonly', width=22)
        self.type_box.pack(side=tk.LEFT, padx=(5, 12))
        self.type_box.bind('<<ComboboxSelected>>', self._type_changed)
        ttk.Label(top, text=u'Filter path/name:').pack(side=tk.LEFT)
        filter_entry = ttk.Entry(top, textvariable=self.filter_var)
        filter_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        filter_entry.bind('<KeyRelease>', self._filter_changed)
        ttk.Label(top, textvariable=self.count_var).pack(side=tk.RIGHT, padx=8)

        body = ttk.Frame(self, padding=(6, 0, 6, 6))
        body.pack(fill=tk.BOTH, expand=True)
        self.files = ttk.Treeview(
            body, columns=('path', 'source'), show='headings',
            selectmode='extended')
        self.files.heading('path', text=u'Relative path')
        self.files.heading('source', text=u'Source')
        self.files.column('path', width=760, anchor=tk.W)
        self.files.column('source', width=130, anchor=tk.W)
        ybar = ttk.Scrollbar(
            body, orient=tk.VERTICAL, command=self.files.yview)
        xbar = ttk.Scrollbar(
            body, orient=tk.HORIZONTAL, command=self.files.xview)
        self.files.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        self.files.bind('<<TreeviewSelect>>', self._selection_changed)
        self.files.grid(row=0, column=0, sticky='nsew')
        ybar.grid(row=0, column=1, sticky='ns')
        xbar.grid(row=1, column=0, sticky='ew')
        body.rowconfigure(0, weight=1)
        body.columnconfigure(0, weight=1)

        bottom = ttk.Frame(self, padding=6)
        bottom.pack(fill=tk.X)
        ttk.Label(
            bottom, text=u'Export destination: %s' %
            self.browser.destination_root).pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.export_button = ttk.Button(
            bottom, text=u'Export selected to project res',
            command=self.export_selected, state=tk.DISABLED)
        self.export_button.pack(side=tk.RIGHT, padx=(6, 0))
        ttk.Button(bottom, text=u'Close', command=self.destroy).pack(
            side=tk.RIGHT)

    def refresh_types(self):
        extensions = sorted(
            set(_extension(path) for path in self.browser.candidates),
            key=lambda value: value.lower())
        values = [u'All file types'] + extensions
        values = [value for value in values if value.lower() != u'.pkg']
        self.type_box.configure(values=values)
        if self.type_var.get() not in values:
            self.type_var.set(u'All file types')

    def _type_changed(self, event=None):
        self.refresh_files()

    def _filter_changed(self, event=None):
        self.refresh_files()

    def refresh_files(self):
        if not self.winfo_exists():
            return
        self.files.delete(*self.files.get_children(''))
        wanted = self.type_var.get()
        query = self.filter_var.get().strip().lower()
        rows = []
        for key, record in self.browser.candidates.items():
            path = record.get('virtual_path') or record.get('source_path') or key
            path = _safe_relative(path)
            ext = _extension(path)
            # PKG files are containers; show their members, not the archive itself.
            if ext == u'.pkg':
                continue
            if wanted != u'All file types' and ext != wanted:
                continue
            if query and query not in path.lower():
                continue
            source = u'Wot client res' if record.get('source_type') == 'local' else u'PKG archive'
            rows.append((path, source, key))
        rows.sort(key=lambda row: row[0].lower())
        for path, source, key in rows:
            self.files.insert('', tk.END, iid=key, values=(path, source))
        self.count_var.set(u'%d files shown' % len(rows))
        self._selection_changed()

    def _selection_changed(self, event=None):
        try:
            selected = self.files.selection()
            self.export_button.configure(
                state=tk.NORMAL if selected and not self.browser.is_busy()
                else tk.DISABLED)
        except Exception:
            pass

    def export_selected(self):
        selected = self.files.selection()
        paths = []
        for iid in selected:
            item = self.files.item(iid, 'values')
            if item:
                paths.append(item[0])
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
                    self.viewer.refresh_files()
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
                            self.viewer._selection_changed()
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
