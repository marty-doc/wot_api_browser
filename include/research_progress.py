# -*- coding: utf-8 -*-
from __future__ import print_function
"""Append-only live research progress journal (Python 2.7 compatible)."""
import datetime
import json
import os
import threading

try:
    from .research_layers import ResearchLayerLedger
except Exception:
    try:
        from research_layers import ResearchLayerLedger
    except Exception:
        ResearchLayerLedger = None


class ResearchProgress(object):
    def __init__(self, root, ui_queue=None, reset=False):
        self.root = os.path.abspath(root)
        self.path = os.path.join(self.root, '_index', 'research_progress.jsonl')
        self.ui_queue = ui_queue
        self.lock = threading.RLock()
        parent = os.path.dirname(self.path)
        if not os.path.isdir(parent):
            os.makedirs(parent)
        if reset:
            for target in (self.path,
                           os.path.join(parent, 'research_layers.json'),
                           os.path.join(parent, 'research_layers.json.bak')):
                try:
                    os.remove(target)
                except OSError:
                    pass
        self.layers = (ResearchLayerLedger(self.root, ui_queue)
                       if ResearchLayerLedger is not None else None)
        if self.layers is not None and not reset:
            # Stream the append-only journal directly into the latest-state
            # ledger. Building a second list of every event briefly duplicates
            # the journal in memory and can exhaust 32-bit Python 2.7 clients.
            self.layers.load_events(self.iter_events())

    def update(self, node_id, name, kind, parent_id, status,
               level=0, details=None):
        row = {
            'node_id': _u(node_id), 'name': _u(name), 'kind': _u(kind),
            'parent_id': _u(parent_id), 'status': _u(status).upper(),
            'level': int(level or 0), 'details': dict(details or {}),
            'updated_utc': datetime.datetime.utcnow().strftime(
                '%Y-%m-%dT%H:%M:%SZ')
        }
        payload = json.dumps(row, ensure_ascii=True, sort_keys=True) + '\n'
        with self.lock:
            stream = open(self.path, 'ab')
            try:
                try:
                    stream.write(payload.encode('utf-8'))
                except Exception:
                    stream.write(payload)
            finally:
                stream.close()
        if self.layers is not None:
            try:
                dispatch_scope = row['details'].get('dispatch_scope')
                if dispatch_scope is not None:
                    self.layers.record_dispatch(dispatch_scope,
                        row['details'].get('dispatch_level', level),
                        node_id, row['status'], row['details'])
                else:
                    self.layers.record(row)
            except Exception:
                pass
        if self.ui_queue is not None:
            self.ui_queue.put(('research_node', row))
        return row

    def iter_events(self):
        """Yield valid journal rows one at a time without retaining the file."""
        try:
            stream = open(self.path, 'rb')
        except IOError:
            return
        try:
            for line in stream:
                try:
                    row = json.loads(line.decode('utf-8'))
                    if isinstance(row, dict) and row.get('node_id'):
                        yield row
                except Exception:
                    # A damaged/partial JSONL row must not hide later records.
                    continue
        finally:
            stream.close()

    def read_events(self):
        """Compatibility helper for callers that explicitly need a list."""
        return list(self.iter_events())

    def can_start_layer(self, scope, level):
        return (self.layers.can_start(scope, level)
                if self.layers is not None else True)

    def layer_state(self, scope, level):
        return (self.layers.layer_state(scope, level)
                if self.layers is not None else None)

    def scope_state(self, scope):
        return (self.layers.scope_state(scope)
                if self.layers is not None else None)

    def flush_layers(self):
        if self.layers is not None:
            return self.layers.snapshot(force=True)
        return None


def _u(value):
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
