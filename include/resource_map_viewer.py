# -*- coding: utf-8 -*-
from __future__ import print_function

"""Standalone Tk window for browsing the unified WoT res resource map."""

import json
import os

try:
    import Tkinter as tk
    import ttk
    import tkFont
except ImportError:
    import tkinter as tk
    from tkinter import ttk
    import tkinter.font as tkFont


def _read_json(path):
    stream = open(path, 'rb')
    try:
        return json.loads(stream.read().decode('utf-8'))
    finally:
        stream.close()


class ResourceMapWindow(object):
    def __init__(self, parent, map_dir, catalog_path=None):
        self.parent = parent
        self.map_dir = map_dir
        self.catalog_path = catalog_path or os.path.join(map_dir, 'catalog.json')
        self.window = tk.Toplevel(parent)
        self.window.title(u'res — Resource Map')
        self.window.geometry('1180x760')
        self.window.minsize(700, 420)
        self.window.resizable(True, True)
        self.drag_state = None
        self._wheel_remainder = 0
        self.tree_frame = None
        self.list_frame = None
        self.tree = None
        self.file_types = None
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
            count = int(row.get('total_count', 0) or 0)
            lines.append((extension, count))
        lines.sort(key=lambda item: (-item[1], item[0].lower()))
        font = tkFont.nametofont('TkFixedFont')
        max_pixels = 0
        for extension, count in lines:
            label = u'%s - %d' % (extension, count)
            max_pixels = max(max_pixels, font.measure(label))
        right_width = max(190, max_pixels + 34)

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
        tree_width = max(900, max_tree_width(root_node) * 8 + 70)
        self.tree.column('#0', stretch=False, width=tree_width, minwidth=300)
        root_id = self._insert_node('', root_node)
        if root_id:
            self.tree.item(root_id, open=True)
            self.tree.see(root_id)

        ttk.Label(right, text=u'File types').pack(anchor=tk.W, pady=(0, 4))
        list_frame = ttk.Frame(right)
        self.list_frame = list_frame
        list_frame.pack(fill=tk.BOTH, expand=True)
        self.file_types = tk.Listbox(
            list_frame, width=max(22, int((max_pixels / 8) + 3)),
            height=20, font='TkFixedFont', activestyle='none',
            exportselection=False)
        type_scroll = ttk.Scrollbar(
            list_frame, orient=tk.VERTICAL, command=self.file_types.yview)
        self.file_types.configure(yscrollcommand=type_scroll.set)
        self.file_types.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        type_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        for extension, count in lines:
            self.file_types.insert(tk.END, u'%s - %d' % (extension, count))

        # Bind wheel events at the application level: on Windows Tk may send
        # them to the widget under the pointer, including themed child widgets.
        self._bind_dragging(self.tree)
        self._bind_dragging(self.file_types)
        self.window.bind_all('<MouseWheel>', self._mouse_wheel, add='+')
        self.window.bind_all('<Shift-MouseWheel>', self._mouse_wheel, add='+')
        self.window.bind_all('<Button-4>', self._wheel_up, add='+')
        self.window.bind_all('<Button-5>', self._wheel_down, add='+')

    def _insert_node(self, parent_id, node):
        if not isinstance(node, dict):
            return ''
        name = node.get('name', '')
        kind = node.get('kind', 'directory')
        if kind == 'directory':
            label = u'%s/' % name
            item_id = self.tree.insert(parent_id, tk.END, text=label, open=False)
            children = node.get('children', [])
            for child in children:
                self._insert_node(item_id, child)
            return item_id
        self.tree.insert(parent_id, tk.END, text=name)
        return ''

    def _bind_dragging(self, widget):
        widget.bind('<ButtonPress-1>', self._drag_start)
        widget.bind('<B1-Motion>', self._drag_motion)
        widget.bind('<ButtonRelease-1>', self._drag_end)

    def _wheel_target(self, event):
        try:
            widget = self.window.winfo_containing(event.x_root, event.y_root)
        except Exception:
            return None
        if widget is None:
            return None
        try:
            if widget.winfo_toplevel() is not self.window:
                return None
            x = event.x_root - self.tree_frame.winfo_rootx()
            y = event.y_root - self.tree_frame.winfo_rooty()
            if (0 <= x < self.tree_frame.winfo_width() and
                    0 <= y < self.tree_frame.winfo_height()):
                return self.tree
            x = event.x_root - self.list_frame.winfo_rootx()
            y = event.y_root - self.list_frame.winfo_rooty()
            if (0 <= x < self.list_frame.winfo_width() and
                    0 <= y < self.list_frame.winfo_height()):
                return self.file_types
        except Exception:
            return None
        return None

    def _mouse_wheel(self, event):
        target = self._wheel_target(event)
        if target is None:
            return None
        delta = getattr(event, 'delta', 0)
        # Accumulate high-resolution wheel deltas instead of discarding
        # events smaller than the traditional Windows 120-unit notch.
        self._wheel_remainder += delta
        units = int(self._wheel_remainder / 120.0)
        self._wheel_remainder -= units * 120
        if units:
            # The wheel is always vertical: scroll the panel currently
            # underneath the pointer. Horizontal tree scrolling stays
            # available through its horizontal scrollbar and mouse drag.
            target.yview_scroll(-units * 3, 'units')
        return 'break'

    def _wheel_up(self, event):
        target = self._wheel_target(event)
        if target is not None:
            target.yview_scroll(-3, 'units')
            return 'break'
        return None

    def _wheel_down(self, event):
        target = self._wheel_target(event)
        if target is not None:
            target.yview_scroll(3, 'units')
            return 'break'
        return None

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


def open_resource_map(parent, map_dir, catalog_path=None):
    """Open the resource map in a separate resizable Toplevel window."""
    return ResourceMapWindow(parent, map_dir, catalog_path)
