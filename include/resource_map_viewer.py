# -*- coding: utf-8 -*-
from __future__ import print_function

"""Standalone Tk window for browsing and selectively copying WoT res resources."""

import json
import os
try:
    import Queue
except ImportError:
    import queue as Queue
import threading

try:
    import Tkinter as tk
    import ttk
    import tkFont
    import tkMessageBox
except ImportError:
    import tkinter as tk
    from tkinter import ttk, font as tkFont, messagebox as tkMessageBox

try:
    from resource_copy_worker import copy_resource_type
except Exception:
    copy_resource_type = None


def _read_json(path):
    stream = open(path, 'rb')
    try:
        return json.loads(stream.read().decode('utf-8'))
    finally:
        stream.close()


class ResourceMapWindow(object):
    def __init__(self, parent, map_dir, catalog_path=None,
                 res_root=None, destination_root=None):
        self.parent = parent
        self.map_dir = map_dir
        self.catalog_path = catalog_path or os.path.join(map_dir, 'catalog.json')
        self.res_root = res_root or ''
        self.destination_root = destination_root or os.path.dirname(map_dir)
        self.window = tk.Toplevel(parent)
        self.window.title(u'res — Resource Map')
        self.window.geometry('1180x760')
        self.window.minsize(700, 420)
        self.window.resizable(True, True)
        self.drag_state = None
        self._wheel_remainder = {'tree': 0, 'types': 0}
        self._wheel_bind_tag = 'ResourceMapWheel_%s' % id(self)
        self._wheel_class_bound = False
        self.tree_frame = None
        self.list_frame = None
        self.tree = None
        self.type_canvas = None
        self.type_rows = None
        self.type_items = []
        self.sort_key = 'count'
        self.sort_reverse = True
        self.file_type_header = None
        self.total_found_header = None
        self.status_var = tk.StringVar()
        self.copy_queue = Queue.Queue()
        self.copy_thread = None
        self._build()

    def _build(self):
        tree_path = os.path.join(self.map_dir, 'resource_tree.json')
        tree_payload = _read_json(tree_path)
        catalog = _read_json(self.catalog_path)
        root_node = tree_payload.get('root', {})
        extensions = catalog.get('extensions', [])

        def max_tree_width(node, depth=0):
            width = len(node.get('name', '')) + depth * 3
            for child in node.get('children', []):
                width = max(width, max_tree_width(child, depth + 1))
            return width

        lines = []
        for row in extensions:
            extension = row.get('extension', '[no extension]')
            if extension.lower() == '.pkg':
                continue
            count = int(row.get('total_count', 0) or 0)
            lines.append((extension, count))
        self.type_items = list(lines)
        self._sort_type_items()
        font = tkFont.nametofont('TkFixedFont')
        max_pixels = max([font.measure(u'%s - %d' % item)
                          for item in lines] or [160])
        right_width = max(330, min(430, max_pixels + 130))

        outer = ttk.Frame(self.window, padding=5)
        outer.pack(fill=tk.BOTH, expand=True)
        outer.columnconfigure(0, weight=1)
        outer.rowconfigure(0, weight=1)

        left = ttk.Frame(outer)
        left.grid(row=0, column=0, sticky='nsew')
        right = ttk.Frame(outer, width=right_width)
        right.grid(row=0, column=2, sticky='ns')
        right.grid_propagate(False)
        ttk.Separator(outer, orient=tk.VERTICAL).grid(
            row=0, column=1, sticky='ns', padx=5)

        ttk.Label(left, text=u'Resource tree').pack(anchor=tk.W, pady=(0, 4))
        tree_frame = ttk.Frame(left)
        self.tree_frame = tree_frame
        tree_frame.pack(fill=tk.BOTH, expand=True)
        self.tree = ttk.Treeview(tree_frame, show='tree', selectmode='browse')
        ybar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL,
                             command=self.tree.yview)
        xbar = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL,
                             command=self.tree.xview)
        self.tree.configure(yscrollcommand=ybar.set, xscrollcommand=xbar.set)
        self.tree.grid(row=0, column=0, sticky='nsew')
        ybar.grid(row=0, column=1, sticky='ns')
        xbar.grid(row=1, column=0, sticky='ew')
        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)
        self.tree.column('#0', stretch=False,
                         width=max(900, max_tree_width(root_node) * 8 + 70),
                         minwidth=300)
        root_id = self._insert_node('', root_node)
        if root_id:
            self.tree.item(root_id, open=True)
            self.tree.see(root_id)

        ttk.Label(right, text=u'File types').pack(anchor=tk.W, pady=(0, 4))
        list_frame = ttk.Frame(right)
        self.list_frame = list_frame
        list_frame.pack(fill=tk.BOTH, expand=True)
        self.type_canvas = tk.Canvas(list_frame, highlightthickness=0,
                                     borderwidth=0)
        type_scroll = ttk.Scrollbar(
            list_frame, orient=tk.VERTICAL, command=self.type_canvas.yview)
        self.type_canvas.configure(yscrollcommand=type_scroll.set)
        self.type_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        type_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.type_rows = ttk.Frame(self.type_canvas)
        self.type_window = self.type_canvas.create_window(
            (0, 0), window=self.type_rows, anchor='nw')
        self.type_rows.bind('<Configure>', self._types_configured)
        self.type_canvas.bind('<Configure>', self._types_canvas_configured)

        header = ttk.Frame(self.type_rows)
        header.pack(fill=tk.X, padx=2, pady=(0, 3))
        ttk.Label(header, text=u'').pack(side=tk.LEFT, padx=(0, 8))
        self.file_type_header = ttk.Button(
            header, text=u'File type', command=lambda: self._sort_types('extension'),
            width=14)
        self.file_type_header.pack(side=tk.LEFT, anchor=tk.W)
        self.total_found_header = ttk.Button(
            header, text=u'Total found', command=lambda: self._sort_types('count'),
            width=14)
        self.total_found_header.pack(side=tk.RIGHT, padx=(4, 8))
        self._render_type_rows()


        ttk.Separator(right, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=5)
        ttk.Label(right, textvariable=self.status_var,
                  wraplength=right_width - 12).pack(fill=tk.X, anchor=tk.W)

        # Install a first-priority bind tag on every widget in this window.
        # Unlike bind_all, it runs before ttk class bindings can consume wheel events.
        self._install_wheel_bindings(self.window)
        self._bind_dragging(self.tree)
        self._bind_dragging(self.type_canvas)
        self.window.after(100, self._poll_copy_queue)

    def _sort_type_items(self):
        if self.sort_key == 'extension':
            self.type_items.sort(
                key=lambda item: item[0].lower(),
                reverse=self.sort_reverse)
        else:
            self.type_items.sort(
                key=lambda item: (item[1], item[0].lower()),
                reverse=self.sort_reverse)

    def _sort_types(self, key):
        if self.sort_key == key:
            self.sort_reverse = not self.sort_reverse
        else:
            self.sort_key = key
            self.sort_reverse = (key == 'count')
        self._sort_type_items()
        self._render_type_rows()

    def _render_type_rows(self):
        # Keep the header frame in place and recreate only resource rows.
        header = self.file_type_header.master
        for child in self.type_rows.winfo_children():
            if child is not header:
                child.destroy()
        if self.sort_key == 'extension':
            file_arrow = u' ↓' if self.sort_reverse else u' ↑'
            count_arrow = u''
        else:
            file_arrow = u''
            count_arrow = u' ↓' if self.sort_reverse else u' ↑'
        self.file_type_header.configure(text=u'File type' + file_arrow)
        self.total_found_header.configure(text=u'Total found' + count_arrow)
        for extension, count in self.type_items:
            row = ttk.Frame(self.type_rows)
            row.pack(fill=tk.X, padx=2, pady=1)
            button = ttk.Button(
                row, text=u'Export', width=8,
                command=lambda ext=extension: self.copy_type(ext))
            button.pack(side=tk.LEFT, padx=(0, 8))
            ttk.Label(row, text=extension,
                      font='TkFixedFont', width=14).pack(
                          side=tk.LEFT, anchor=tk.W)
            ttk.Label(row, text=u'%d' % count,
                      font='TkFixedFont', anchor=tk.E).pack(
                          side=tk.RIGHT, padx=(4, 8))
        self.type_rows.update_idletasks()
        self.type_canvas.configure(scrollregion=self.type_canvas.bbox('all'))
        self._install_wheel_bindings(self.type_rows)

    def _types_configured(self, event):
        self.type_canvas.configure(scrollregion=self.type_canvas.bbox('all'))

    def _types_canvas_configured(self, event):
        self.type_canvas.itemconfigure(self.type_window, width=event.width)

    def _insert_node(self, parent_id, node):
        if not isinstance(node, dict):
            return ''
        name = node.get('name', '')
        kind = node.get('kind', 'directory')
        if kind == 'directory':
            item_id = self.tree.insert(
                parent_id, tk.END, text=u'%s/' % name, open=False)
            for child in node.get('children', []):
                self._insert_node(item_id, child)
            return item_id
        self.tree.insert(parent_id, tk.END, text=name)
        return ''

    def _bind_dragging(self, widget):
        widget.bind('<ButtonPress-1>', self._drag_start)
        widget.bind('<B1-Motion>', self._drag_motion)
        widget.bind('<ButtonRelease-1>', self._drag_end)

    def _install_wheel_bindings(self, widget):
        """Give this window's widgets a wheel handler before ttk class bindings."""
        if not self._wheel_class_bound:
            self.window.bind_class(
                self._wheel_bind_tag, '<MouseWheel>', self._mouse_wheel)
            self.window.bind_class(
                self._wheel_bind_tag, '<Button-4>', self._wheel_up)
            self.window.bind_class(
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
            wx, wy = self.window.winfo_rootx(), self.window.winfo_rooty()
            ww, wh = self.window.winfo_width(), self.window.winfo_height()
            if not (wx <= x < wx + ww and wy <= y < wy + wh):
                return None
            # The whole window responds: left side scrolls the resource tree;
            # right side, headers, divider and status area scroll file types.
            split_x = self.list_frame.winfo_rootx()
            if x < split_x:
                return 'tree'
            return 'types'
        except Exception:
            return None

    def _scroll_wheel(self, event, direction=None):
        target = self._wheel_target(event)
        if target is None:
            return None
        widget = self.tree if target == 'tree' else self.type_canvas
        if direction is None:
            delta = getattr(event, 'delta', 0)
            self._wheel_remainder[target] += delta
            units = int(self._wheel_remainder[target] / 120.0)
            self._wheel_remainder[target] -= units * 120
            if units:
                widget.yview_scroll(-units * 3, 'units')
        else:
            widget.yview_scroll(direction * 3, 'units')
        return 'break'

    def _mouse_wheel(self, event):
        return self._scroll_wheel(event)

    def _wheel_up(self, event):
        return self._scroll_wheel(event, -1)

    def _wheel_down(self, event):
        return self._scroll_wheel(event, 1)

    def copy_type(self, extension):
        if self.copy_thread is not None and self.copy_thread.is_alive():
            tkMessageBox.showinfo(
                u'Resource copy', u'Wait until the current file type copy finishes.',
                parent=self.window)
            return
        if copy_resource_type is None:
            tkMessageBox.showerror(
                u'Resource copy', u'Copy worker could not be loaded.', parent=self.window)
            return
        if not self.res_root or not os.path.isdir(self.res_root):
            tkMessageBox.showerror(
                u'Resource copy', u'Original res folder is not available.', parent=self.window)
            return
        if not tkMessageBox.askyesno(
                u'Copy resource type',
                u'Copy all %s files from the original client into the project res folder?\n\n'
                u'Files with the same relative path will be replaced. PKG archive names '
                u'will not be added to the output folder structure.' % extension,
                parent=self.window):
            return
        self.status_var.set(u'Copying %s files...' % extension)

        def run_copy():
            try:
                manifest_path = os.path.join(
                    self.map_dir, 'client_map_manifest.json')
                def progress(counts, current):
                    self.copy_queue.put(('progress', extension, dict(counts), current))
                result = copy_resource_type(
                    self.res_root, self.map_dir, manifest_path, extension,
                    self.destination_root, progress)
                self.copy_queue.put(('finished', extension, result, ''))
            except Exception as exc:
                self.copy_queue.put(('finished', extension, None, str(exc)))

        self.copy_thread = threading.Thread(target=run_copy)
        self.copy_thread.daemon = True
        self.copy_thread.start()

    def _poll_copy_queue(self):
        try:
            while True:
                item = self.copy_queue.get_nowait()
                if item[0] == 'progress':
                    _kind, extension, counts, current = item
                    self.status_var.set(
                        u'%s: copied %d / matched %d — %s' % (
                            extension, counts.get('copied', 0),
                            counts.get('matched', 0), current))
                elif item[0] == 'finished':
                    _kind, extension, result, error = item
                    if result is None:
                        self.status_var.set(u'Copy failed: %s' % error)
                        tkMessageBox.showerror(
                            u'Resource copy', error, parent=self.window)
                    else:
                        self.status_var.set(
                            u'%s: copied %d (replaced %d), errors %d.' % (
                                extension, result.get('copied', 0),
                                result.get('replaced', 0),
                                result.get('errors', 0)))
                        details = u'Extension: %s\nMatched: %d\nCopied: %d\nReplaced: %d\nErrors: %d\nCopied size: %.2f MB' % (
                            extension, result.get('matched', 0),
                            result.get('copied', 0),
                            result.get('replaced', 0),
                            result.get('errors', 0),
                            result.get('bytes', 0) / (1024.0 * 1024.0))
                        if result.get('errors_detail'):
                            details += u'\n\nFirst errors:\n' + u'\n'.join(
                                result['errors_detail'][:10])
                        tkMessageBox.showinfo(
                            u'Resource copy completed', details, parent=self.window)
        except Queue.Empty:
            pass
        try:
            if self.window.winfo_exists():
                self.window.after(100, self._poll_copy_queue)
        except Exception:
            pass

    def _drag_start(self, event):
        self.drag_state = {
            'widget': event.widget, 'x': event.x, 'y': event.y,
            'moved': False
        }

    def _drag_motion(self, event):
        state = self.drag_state
        if not state or state.get('widget') is not event.widget:
            return
        dx = event.x - state['x']
        dy = event.y - state['y']
        if not state['moved'] and abs(dx) + abs(dy) < 6:
            return
        state['moved'] = True
        if dx:
            event.widget.xview_scroll(int(-dx / 12), 'units')
        if dy:
            event.widget.yview_scroll(int(-dy / 12), 'units')
        state['x'] = event.x
        state['y'] = event.y
        return 'break'

    def _drag_end(self, event):
        state = self.drag_state
        self.drag_state = None
        if state and state.get('moved'):
            return 'break'
        return None


def open_resource_map(parent, map_dir, catalog_path=None,
                      res_root=None, destination_root=None):
    """Open the res map with per-extension copy actions."""
    return ResourceMapWindow(
        parent, map_dir, catalog_path, res_root, destination_root)
