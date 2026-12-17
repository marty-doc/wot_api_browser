# -*- coding: utf-8 -*-
from __future__ import print_function
"""Current run status persistence; deliberately contains no traversal queue."""
import datetime
import json
import os
import tempfile

class RunStatusStore(object):
    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.system_root = os.path.join(self.root, '_system')
        if not os.path.isdir(self.system_root):
            os.makedirs(self.system_root)
        self.run_status_path = os.path.join(self.system_root, 'run_status.json')
        self.manifest_path = os.path.join(self.system_root, 'status.json')

    def _write(self, path, payload):
        data = json.dumps(payload, ensure_ascii=True, sort_keys=True,
                          indent=2).encode('utf-8')
        fd, temp_path = tempfile.mkstemp(prefix='.run_status_', dir=os.path.dirname(path))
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
            if os.path.exists(path):
                os.remove(path)
            os.rename(temp_path, path)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def write_status(self, state):
        payload = dict(state or {})
        payload['updated_utc'] = datetime.datetime.utcnow().strftime(
            '%Y-%m-%dT%H:%M:%SZ')
        self._write(self.run_status_path, payload)

    def flush(self, status='ready', extra=None):
        payload = {
            'status': status,
            'updated_utc': datetime.datetime.utcnow().strftime(
                '%Y-%m-%dT%H:%M:%SZ')
        }
        if extra:
            payload.update(extra)
        self._write(self.manifest_path, payload)
