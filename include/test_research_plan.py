# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import tempfile

from research_plan import PHASES, initialize_plan, update_phase


def run():
    root = tempfile.mkdtemp(prefix='wot_research_plan_test_')
    try:
        path = initialize_plan(root, 'full')
        with open(path, 'rb') as stream:
            data = json.loads(stream.read().decode('utf-8'))
        ids = [row.get('id') for row in data.get('phases', [])]
        expected = ['runtime_baseline', 'native_engine',
                    'component_registries', 'vfs_inventory']
        assert ids == expected
        assert [row.get('order') for row in data['phases']] == list(range(1, 5))
        rows_by_id = dict((row['id'], row) for row in data['phases'])
        assert rows_by_id['component_registries']['requires'] == ['native_engine']
        assert rows_by_id['vfs_inventory']['requires'] == ['runtime_baseline', 'native_engine']
        update_phase(root, 'runtime_baseline', 'complete', {'loaded_modules': 12})
        update_phase(root, 'component_registries', 'running', {'registries': 2})
        with open(path, 'rb') as stream:
            data = json.loads(stream.read().decode('utf-8'))
        rows = dict((row['id'], row) for row in data['phases'])
        assert rows['runtime_baseline']['status'] == 'complete'
        assert rows['runtime_baseline']['details']['loaded_modules'] == 12
        assert rows['component_registries']['status'] == 'running'
        fresh_path = initialize_plan(root, 'full')
        with open(fresh_path, 'rb') as stream:
            fresh = json.loads(stream.read().decode('utf-8'))
        fresh_rows = dict((row['id'], row) for row in fresh['phases'])
        assert fresh_rows['runtime_baseline']['status'] == 'pending'
        assert fresh_rows['component_registries']['status'] == 'pending'
        assert fresh.get('run_policy') == 'always_start_from_root_ignore_legacy_checkpoints'
        assert fresh.get('execution_policy') == 'fresh_strictly_sequential_top_down_each_run'
        assert 'resume_rule' not in fresh
        update_phase(root, 'runtime_baseline', 'failed', {'reason': 'test'})
        with open(fresh_path, 'rb') as stream:
            failed_plan = json.loads(stream.read().decode('utf-8'))
        failed_row = dict((row['id'], row) for row in failed_plan['phases'])['runtime_baseline']
        assert failed_row['status'] == 'failed'
        assert failed_row['completed_utc']
        assert os.path.getsize(fresh_path) < 99 * 1024 * 1024
        print('PASS: ordered top-down plan resets every Full Scan and preserves failure status')
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == '__main__':
    run()
