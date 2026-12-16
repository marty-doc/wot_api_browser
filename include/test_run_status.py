# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from include.run_status import RunStatusStore

# Import all extracted workers through the same package path used by the app.
from include.research_workers import LiveScanner
from include.static_research_worker import StaticScriptScanner
from include.vfs_inventory_worker import VFSInventoryMixin


def run():
    root = tempfile.mkdtemp(prefix='wot_run_status_')
    try:
        store = RunStatusStore(root)
        store.write_status({
            'status': 'running',
            'stage': 'vfs_inventory',
            'scan_mode': 'full'
        })
        store.flush('incomplete', {'last_scan_status': 'incomplete'})
        with open(store.run_status_path, 'rb') as stream:
            run_state = json.loads(stream.read().decode('utf-8'))
        with open(store.manifest_path, 'rb') as stream:
            manifest = json.loads(stream.read().decode('utf-8'))
        assert run_state.get('status') == 'running'
        assert manifest.get('status') == 'incomplete'
        assert not os.path.exists(os.path.join(root, '_system', 'checkpoints'))
        assert LiveScanner is not None
        assert StaticScriptScanner is not None
        assert VFSInventoryMixin is not None
    finally:
        shutil.rmtree(root)
    print('run status and research worker imports: OK')


if __name__ == '__main__':
    run()
