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
        expected = ['runtime_baseline', 'native_engine', 'vfs_inventory',
                    'python_source', 'network_contracts', 'resource_details',
                    'cross_references', 'api_signatures', 'live_states',
                    'diagnostics_docs']
        assert ids == expected
        assert [row.get('order') for row in data['phases']] == list(range(1, 11))
        rows_by_id = dict((row['id'], row) for row in data['phases'])
        assert rows_by_id['python_source']['source_priority'][0] == 'res/scripts'
        assert rows_by_id['network_contracts']['requires'] == ['python_source']
        assert rows_by_id['resource_details']['requires'] == ['network_contracts']
        assert rows_by_id['api_signatures']['requires'] == ['cross_references']
        update_phase(root, 'runtime_baseline', 'complete', {'loaded_modules': 12})
        update_phase(root, 'python_source', 'running', {'source_root': 'res/scripts'})
        with open(path, 'rb') as stream:
            data = json.loads(stream.read().decode('utf-8'))
        rows = dict((row['id'], row) for row in data['phases'])
        assert rows['runtime_baseline']['status'] == 'complete'
        assert rows['runtime_baseline']['details']['loaded_modules'] == 12
        assert rows['python_source']['status'] == 'running'
        assert rows['live_states']['status'] == 'pending_user_state'
        resumed_path = initialize_plan(root, 'incremental')
        with open(resumed_path, 'rb') as stream:
            resumed = json.loads(stream.read().decode('utf-8'))
        resumed_rows = dict((row['id'], row) for row in resumed['phases'])
        assert resumed_rows['runtime_baseline']['status'] == 'complete'
        assert resumed_rows['python_source']['status'] == 'running'
        assert os.path.getsize(path) < 99 * 1024 * 1024
        print('PASS: ordered top-down research plan and phase checkpoints')
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == '__main__':
    run()
