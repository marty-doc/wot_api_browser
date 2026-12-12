# -*- coding: utf-8 -*-
from __future__ import print_function

import os
import shutil
import tempfile

from decompile_tool import collect_pyc_files, decompile_tree


def _assert(condition, message):
    if not condition:
        raise AssertionError(message)


def run_tests():
    root = tempfile.mkdtemp(prefix='wot_decompile_tool_test_')
    try:
        res_root = os.path.join(root, 'res')
        temp_root = os.path.join(root, 'temp')
        nested = os.path.join(res_root, 'scripts', 'client', 'nested')
        if not os.path.isdir(nested):
            os.makedirs(nested)
        if not os.path.isdir(temp_root):
            os.makedirs(temp_root)

        first = os.path.join(nested, 'first.pyc')
        with open(first, 'wb') as stream:
            stream.write(b'fake-bytecode')
        existing_pyc = os.path.join(nested, 'already.pyc')
        existing_py = os.path.join(nested, 'already.py')
        with open(existing_pyc, 'wb') as stream:
            stream.write(b'fake-bytecode')
        with open(existing_py, 'wb') as stream:
            stream.write(b'# keep existing source\n')

        found = collect_pyc_files(res_root)
        _assert(len(found) == 2, 'Recursive .pyc discovery failed')

        def fake_worker(request):
            _assert(os.path.isfile(request['input_path']),
                    'Worker input must be copied into TEMP')
            _assert(request['input_path'].startswith(temp_root),
                    'Worker must never receive the original res .pyc path')
            with open(request['output_path'], 'wb') as stream:
                stream.write(b'# decompiled output\n')
            return {'status': 'success', 'message': 'test'}

        messages = []
        progress = []
        stats = decompile_tree(
            res_root, temp_root,
            progress_callback=lambda *args: progress.append(args),
            log_callback=messages.append,
            worker=fake_worker)

        output = os.path.join(nested, 'first.py')
        _assert(os.path.isfile(output), 'Decompiled .py was not installed beside .pyc')
        with open(output, 'rb') as stream:
            _assert(stream.read() == b'# decompiled output\n',
                    'Installed output content mismatch')
        with open(first, 'rb') as stream:
            _assert(stream.read() == b'fake-bytecode',
                    'Original .pyc must remain unchanged')
        with open(existing_py, 'rb') as stream:
            _assert(stream.read() == b'# keep existing source\n',
                    'Existing .py source must not be overwritten')
        partial_output = os.path.join(nested, 'partial.py')
        with open(partial_output, 'rb') as stream:
            _assert(stream.read() == b'# decompiled output\\n',
                    'Invalid partial .py output should be replaced')
        backup = os.path.join(temp_root, 'existing_py_backups',
                              os.path.join('scripts', 'client', 'nested', 'partial.py.invalid'))
        _assert(os.path.isfile(backup),
                'Invalid prior .py output should be preserved in TEMP backup')
        _assert(stats.get('found') == 3 and stats.get('success') == 2,
                'Incorrect decompilation statistics')
        _assert(stats.get('skipped_existing') == 1,
                'Existing .py must be counted as skipped')
        _assert(len(progress) == 3, 'Progress callback should run for every candidate')
        _assert(any('Decompile finished:' in item for item in messages),
                'Final summary is missing from log')
        print('Batch decompile tool tests passed.')
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == '__main__':
    run_tests()
