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

        output_root = os.path.join(temp_root, 'decompiled_res')
        output = os.path.join(output_root, 'scripts', 'client', 'nested', 'first.py')
        _assert(os.path.isfile(output), 'Decompiled .py was not written under TEMP')
        with open(output, 'rb') as stream:
            _assert(stream.read() == b'# decompiled output\n',
                    'Installed output content mismatch')
        with open(first, 'rb') as stream:
            _assert(stream.read() == b'fake-bytecode',
                    'Original .pyc must remain unchanged')
        with open(existing_py, 'rb') as stream:
            _assert(stream.read() == b'# keep existing source\n',
                    'Existing source .py must remain unchanged')
        existing_output = os.path.join(
            output_root, 'scripts', 'client', 'nested', 'already.py')
        _assert(os.path.isfile(existing_output),
                'Existing source .pyc must also be decompiled into TEMP')
        backup = os.path.join(temp_root, 'existing_py_backups',
                              os.path.join('scripts', 'client', 'nested', 'already.py.bak'))
        _assert(not os.path.exists(backup),
                'Source .py must never be replaced or backed up')
        _assert(stats.get('found') == 2 and stats.get('success') == 2,
                'Incorrect decompilation statistics')
        _assert(stats.get('replaced') == 1,
                'Replacement count must include overwritten .py files')
        _assert(stats.get('skipped_existing') == 0,
                'Existing .py files must not be skipped')
        _assert(len(progress) == 2, 'Progress callback should run for every candidate')
        _assert(any('Decompile finished:' in item for item in messages),
                'Final summary is missing from log')

        diagnostic_messages = []
        def unsupported_worker(request):
            return {
                'status': 'unsupported',
                'code': 'BYTECODE_MAGIC_MISMATCH',
                'message': 'Test magic mismatch',
                'details': {
                    'actual_magic': '00000000',
                    'expected_magic': '03f30d0a',
                    'interpreter_version': '2.7.18',
                    'source_size': 13
                }
            }
        decompile_tree(
            res_root, temp_root, log_callback=diagnostic_messages.append,
            worker=unsupported_worker)
        unsupported_log = '\\n'.join(diagnostic_messages)
        for field in ('[UNSUPPORTED]', 'Operation:', 'Source:',
                      'Destination:', 'BYTECODE_MAGIC_MISMATCH',
                      'Actual Magic:', 'Expected Magic:'):
            _assert(field in unsupported_log,
                    'Unsupported diagnostic is missing: ' + field)

        diagnostic_messages = []
        def failing_worker(request):
            return {
                'status': 'error',
                'code': 'DECOMPILATION_FAILED',
                'message': 'Synthetic decompiler failure',
                'details': {
                    'exception_type': 'RuntimeError',
                    'traceback': 'Traceback (most recent call last):\\nRuntimeError: test'
                }
            }
        decompile_tree(
            res_root, temp_root, log_callback=diagnostic_messages.append,
            worker=failing_worker)
        error_log = '\\n'.join(diagnostic_messages)
        for field in ('[ERROR]', 'Operation:', 'Source:',
                      'Destination:', 'Error type: RuntimeError',
                      'Error message: Synthetic decompiler failure',
                      'Traceback:', 'RuntimeError: test'):
            _assert(field in error_log,
                    'Structured error diagnostic is missing: ' + field)
        print('Batch decompile tool tests passed.')
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == '__main__':
    run_tests()
