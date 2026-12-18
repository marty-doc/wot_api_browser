# -*- coding: utf-8 -*-
from __future__ import print_function
"""Unified live layer ledger for all research workers (Python 2.7 compatible)."""
import datetime
import json
import os
import tempfile
import threading

ACTIVE = set((
    'DISCOVERED', 'QUEUED', 'PENDING', 'PENDING_USER_STATE',
    'INSPECTING', 'PARTIAL',
    'REFERENCED_NOT_VERIFIED',
    'UNKNOWN_INCOMPLETE_INVENTORY', 'DISCOVERED_PATH_ONLY',
    'AMBIGUOUS_REFERENCE'
))
GAPS = set((
    'UNKNOWN', 'UNAVAILABLE', 'NOT_LOADED_AT_SCAN',
    'INTROSPECTION_UNSUPPORTED', 'UNSUPPORTED', 'BYTECODE_UNSUPPORTED',
    'PARSE_ERROR', 'DECODE_ERROR', 'UNSUPPORTED_FORMAT', 'ERROR', 'FAILED'
))
SNAPSHOT_INTERVAL = 250

TERMINAL = set((
    'INSPECTED', 'VERIFIED', 'COMPLETE', 'DECODED', 'PARSED',
    'SOURCE_PARSED', 'BUILTIN_LOADED', 'SKIPPED', 'NOT_APPLICABLE',
    'COMPLETE_WITH_GAPS'
))


def _text(value):
    if value is None:
        return u''
    try:
        value_type = unicode
    except NameError:
        value_type = str
    if isinstance(value, value_type):
        return value
    try:
        return value.decode('utf-8', 'replace')
    except Exception:
        try:
            return value_type(value)
        except Exception:
            return u''


def _scope(node_id):
    value = _text(node_id).split(':', 1)[0]
    return value.split('.', 1)[0] or 'other'


def _now():
    return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')


class ResearchLayerLedger(object):
    """Latest per-node state grouped by source scope and reported depth.

    This is a shared progress/barrier ledger. It does not itself dispatch work;
    workers remain responsible for respecting their source-specific queues.
    """
    def __init__(self, root, ui_queue=None):
        self.root = os.path.abspath(root)
        self.path = os.path.join(self.root, '_index', 'research_layers.json')
        self.ui_queue = ui_queue
        self.lock = threading.RLock()
        self.nodes = {}
        # Compact counters avoid rescanning every node for barrier/state queries.
        self.scope_levels = {}
        self.updates = 0
        self.last_snapshot = {}
        parent = os.path.dirname(self.path)
        if not os.path.isdir(parent):
            os.makedirs(parent)

    def _row_scope_level(self, node_id, row):
        details = row.get('details') or {}
        scope = _text(row.get('scope') or details.get('dispatch_scope') or
                      _scope(node_id))
        try:
            level = max(0, int(row.get('level', 0) or
                               details.get('dispatch_level', 0) or 0))
        except Exception:
            level = 0
        return scope, level

    def _index_change(self, node_id, old_row, new_row):
        """Update aggregate counters when a node changes scope, level or status."""
        if old_row is not None:
            old_scope, old_level = self._row_scope_level(node_id, old_row)
            old_status = _text(old_row.get('status') or 'UNKNOWN').upper()
            bucket = self.scope_levels.get(old_scope, {}).get(old_level)
            if bucket is not None:
                bucket['total'] = max(0, bucket['total'] - 1)
                if old_status in ACTIVE:
                    bucket['pending'] = max(0, bucket['pending'] - 1)
                if not bucket['total']:
                    del self.scope_levels[old_scope][old_level]
                    if not self.scope_levels[old_scope]:
                        del self.scope_levels[old_scope]
        if new_row is not None:
            new_scope, new_level = self._row_scope_level(node_id, new_row)
            new_status = _text(new_row.get('status') or 'UNKNOWN').upper()
            levels = self.scope_levels.setdefault(new_scope, {})
            bucket = levels.setdefault(new_level, {'total': 0, 'pending': 0})
            bucket['total'] += 1
            if new_status in ACTIVE:
                bucket['pending'] += 1

    def load_events(self, rows):
        with self.lock:
            self.nodes = {}
            self.scope_levels = {}
            for row in rows or []:
                if isinstance(row, dict) and row.get('node_id'):
                    node_id = _text(row.get('node_id'))
                    old_row = self.nodes.get(node_id)
                    self._index_change(node_id, old_row, row)
                    self.nodes[node_id] = dict(row)
        return self.snapshot()

    def record(self, row):
        node_id = _text(row.get('node_id'))
        if not node_id:
            return None
        with self.lock:
            old_row = self.nodes.get(node_id)
            self._index_change(node_id, old_row, row)
            self.nodes[node_id] = dict(row)
            self.updates += 1
            if self.updates >= SNAPSHOT_INTERVAL:
                return self.snapshot(force=True)
            return None

    def snapshot(self, force=True):
        with self.lock:
            grouped = {}
            for node_id, row in self.nodes.items():
                scope = _text(row.get('scope') or
                    row.get('details', {}).get('dispatch_scope') or
                    _scope(node_id))
                try:
                    level = max(0, int(row.get('level', 0) or 0))
                except Exception:
                    level = 0
                bucket = grouped.setdefault(scope, {})
                bucket.setdefault(level, []).append(row)

            scopes = []
            for scope in sorted(grouped.keys()):
                level_rows = []
                pending_levels = []
                deepest_complete = -1
                for level in sorted(grouped[scope].keys()):
                    rows = grouped[scope][level]
                    counts = {}
                    pending = 0
                    gaps = 0
                    for row in rows:
                        status = _text(row.get('status') or 'UNKNOWN').upper()
                        counts[status] = counts.get(status, 0) + 1
                        if status in ACTIVE:
                            pending += 1
                        if status in GAPS:
                            gaps += 1
                    settled = len(rows) - pending
                    state = ('IN_PROGRESS' if pending else
                             'COMPLETE_WITH_GAPS' if gaps else 'COMPLETE')
                    if pending:
                        pending_levels.append(level)
                    else:
                        deepest_complete = max(deepest_complete, level)
                    level_rows.append({
                        'level': level, 'node_count': len(rows),
                        'settled_count': settled, 'pending_count': pending,
                        'coverage_gap_count': gaps,
                        'completion_percent': (100.0 * settled / len(rows))
                            if rows else 100.0,
                        'status_counts': counts, 'state': state
                    })
                frontier = min(pending_levels) if pending_levels else None
                scopes.append({
                    'scope': scope, 'node_count': sum(
                        row['node_count'] for row in level_rows),
                    'next_open_level': frontier,
                    'deepest_complete_level': deepest_complete,
                    'advance_allowed': frontier is None,
                    'levels': level_rows
                })
            payload = {
                'schema_version': 1, 'updated_utc': _now(),
                'node_count': len(self.nodes), 'scopes': scopes
            }
            should_publish = force or self.updates >= 10
            if should_publish:
                self._write(payload)
                self.updates = 0
                self.last_snapshot = payload
                if self.ui_queue is not None:
                    self.ui_queue.put(('research_layers', payload))
            return payload

    def record_dispatch(self, scope, level, task_id, status, details=None):
        """Register/update a task in the shared execution queue."""
        task_id = _text(task_id)
        row = {'node_id': task_id, 'status': _text(status).upper(),
               'scope': _text(scope), 'level': max(0, int(level or 0)),
               'details': dict(details or {})}
        with self.lock:
            current = dict(self.nodes.get(task_id, {}))
            merged = dict(current)
            merged.update(row)
            self._index_change(task_id, current if current else None, merged)
            self.nodes[task_id] = merged
            self.updates += 1
            publish = self.updates >= SNAPSHOT_INTERVAL
        if publish:
            self.snapshot(force=True)
        return row

    def can_start(self, scope, level):
        """Block deeper work until all lower layers are settled."""
        scope = _text(scope)
        level = max(0, int(level or 0))
        with self.lock:
            for row_level, counts in self.scope_levels.get(scope, {}).items():
                if row_level < level and counts['pending']:
                    return False
            if scope == 'resources' and level > 0:
                for counts in self.scope_levels.get('contracts', {}).values():
                    if counts['pending']:
                        return False
            return True

    def layer_state(self, scope, level):
        scope = _text(scope)
        level = max(0, int(level or 0))
        with self.lock:
            counts = self.scope_levels.get(scope, {}).get(
                level, {'total': 0, 'pending': 0})
            total = counts['total']
            pending = counts['pending']
        return {'scope': scope, 'level': level, 'total': total,
                'pending': pending, 'complete': bool(total) and not pending,
                'advance_allowed': not pending}

    def scope_state(self, scope):
        scope = _text(scope)
        with self.lock:
            levels = self.scope_levels.get(scope, {})
            total = sum(item['total'] for item in levels.values())
            pending = sum(item['pending'] for item in levels.values())
        return {'scope': scope, 'total': total, 'pending': pending,
                'settled': total - pending,
                'complete': bool(total) and not pending}

    def _write(self, payload):
        raw = json.dumps(payload, ensure_ascii=True, sort_keys=True,
                         indent=2).encode('utf-8')
        parent = os.path.dirname(self.path)
        fd, temp_path = tempfile.mkstemp(prefix='.layers_', dir=parent)
        try:
            stream = os.fdopen(fd, 'wb')
            try:
                stream.write(raw)
                stream.flush()
                try:
                    os.fsync(stream.fileno())
                except Exception:
                    pass
            finally:
                stream.close()
            backup_path = self.path + '.bak'
            if os.path.exists(backup_path):
                if not os.path.exists(self.path):
                    os.rename(backup_path, self.path)
                else:
                    os.remove(backup_path)
            moved_old = False
            if os.path.exists(self.path):
                os.rename(self.path, backup_path)
                moved_old = True
            try:
                os.rename(temp_path, self.path)
            except Exception:
                if moved_old and os.path.exists(backup_path) and not os.path.exists(self.path):
                    os.rename(backup_path, self.path)
                raise
            if os.path.exists(backup_path):
                os.remove(backup_path)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)
