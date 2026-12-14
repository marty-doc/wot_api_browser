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
                           os.path.join(parent, 'research_layers.json')):
                try:
                    os.remove(target)
                except OSError:
                    pass
        self.layers = (ResearchLayerLedger(self.root, ui_queue)
                       if ResearchLayerLedger is not None else None)
        if self.layers is not None and not reset:
            self.layers.load_events(self.read_events())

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
                stream.flush()
            finally:
                stream.close()
        if self.layers is not None:
            try:
                self.layers.record(row)
            except Exception:
                pass
        if self.ui_queue is not None:
            self.ui_queue.put(('research_node', row))
        return row

    def read_events(self):
        rows = []
        try:
            stream = open(self.path, 'rb')
            try:
                for line in stream:
                    try:
                        row = json.loads(line.decode('utf-8'))
                        if isinstance(row, dict) and row.get('node_id'):
                            rows.append(row)
                    except Exception:
                        continue
            finally:
                stream.close()
        except IOError:
            pass
        return rows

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
