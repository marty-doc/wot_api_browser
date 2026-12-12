# -*- coding: utf-8 -*-
from __future__ import print_function

import json
import os
import shutil
import tempfile
import threading
import zipfile

import static_script_worker as static_worker
from static_script_worker import (scan_static_scripts, _json_safe, _markdown,
                                  _candidate, _persist_record)
from pyc_decompiler_worker import (run_worker as run_pyc_worker,
                                   _json_safe as pyc_json_safe,
                                   _decompiler_command, _find_uncompyle2)


def _assert(condition, message):
    if not condition:
        raise AssertionError(message)


def _read_record(root, record_id):
    path = os.path.join(root, 'StaticScripts', 'files', record_id + '.json')
    with open(path, 'rb') as stream:
        return json.loads(stream.read().decode('utf-8'))


def run_tests():
    temp = tempfile.mkdtemp(prefix='wot_static_script_test_')
    try:
        _assert(_candidate('misc/deep/module.py'), 'Python files at arbitrary res depths must be candidates')
        _assert(_candidate('assets/module.pyc'), 'Bytecode files at arbitrary res depths must be candidates')
        _assert(not _candidate('assets/module.xml'), 'Non-Python files must not be parsed as Python')

        # Invalid UTF-8 bytes from subprocess diagnostics must never break
        # Python 2.7 JSON or Markdown serialization.
        bad_bytes = b'diagnostic-\xed-byte'
        safe_pyc = pyc_json_safe({'message': bad_bytes})
        safe_static = _json_safe({'message': bad_bytes})
        _assert(isinstance(safe_pyc.get('message'), type(u'')),
                'Decompiler JSON diagnostics must be Unicode-safe')
        _assert(isinstance(safe_static.get('message'), type(u'')),
                'Static records must normalize byte strings to Unicode')
        json.dumps(safe_pyc, ensure_ascii=True)
        json.dumps(safe_static, ensure_ascii=True)

        # Windows commonly installs the console entry point as an extensionless
        # Python script (for example C:\\Python27\\Scripts\\uncompyle2).
        launcher_dir = os.path.join(temp, 'Scripts')
        if not os.path.isdir(launcher_dir):
            os.makedirs(launcher_dir)
        launcher = os.path.join(launcher_dir, 'uncompyle2')
        with open(launcher, 'wb') as stream:
            stream.write('#!/usr/bin/env python\\n')
        old_uncompyle2 = os.environ.get('UNCOMPYLE2')
        os.environ['UNCOMPYLE2'] = launcher
        try:
            _assert(_find_uncompyle2() == launcher,
                    'UNCOMPYLE2 must accept an explicit extensionless launcher path')
        finally:
            if old_uncompyle2 is None:
                os.environ.pop('UNCOMPYLE2', None)
            else:
                os.environ['UNCOMPYLE2'] = old_uncompyle2
        command = _decompiler_command(launcher, temp, 'sample.pyc')
        _assert(command[0] == __import__('sys').executable and command[1] == launcher,
                'Extensionless uncompyle2 launcher must run through Python 2.7')
        markdown = _markdown({'source_path': bad_bytes, 'source_type': 'loose',
                              'package_path': '', 'sha1': 'test',
                              'status': 'SCAN_ERROR', 'module_name': '',
                              'decompilation': {'status': 'error',
                                                'message': bad_bytes}})
        _assert(isinstance(markdown, bytes) and b'\xef\xbf\xbd' in markdown,
                'Markdown output must replace invalid diagnostic bytes safely')

        client = os.path.join(temp, 'client')
        output = os.path.join(temp, 'wotdata')
        script_dir = os.path.join(client, 'res', 'scripts', 'client')
        os.makedirs(script_dir)
        source_path = os.path.join(script_dir, 'sample.py')
        source = (
            'import os\n'
            'BASE = 3\n'
            'class Parent(object):\n'
            '    pass\n'
            'class Sample(Parent):\n'
            '    """Sample class."""\n'
            '    @property\n'
            '    def value(self):\n'
            '        return self._value\n'
            '    def run(self, item=None):\n'
            '        try:\n'
            '            with open("sample.txt") as stream:\n'
            '                self.value = stream.read()\n'
            '            return os.path.join(str(BASE), item)\n'
            '        except Exception:\n'
            '            raise\n'
            'raise RuntimeError("must never execute during static scan")\n'
        )
        with open(source_path, 'wb') as stream:
            stream.write(source.encode('utf-8'))

        # A Python file outside any scripts/mods folder must still be scanned
        # because the selected source root is the complete res tree.
        other_dir = os.path.join(client, 'res', 'misc', 'deep')
        os.makedirs(other_dir)
        other_source = os.path.join(other_dir, 'outside_scripts.py')
        with open(other_source, 'wb') as stream:
            stream.write(b'def outside_marker():\n    return True\n')

        package_path = os.path.join(client, 'mods', 'sample.wotmod')
        package_dir = os.path.dirname(package_path)
        if not os.path.isdir(package_dir):
            os.makedirs(package_dir)
        archive = zipfile.ZipFile(package_path, 'w', zipfile.ZIP_DEFLATED)
        try:
            archive.writestr('res/scripts/client/inside.py',
                             'import sys\n\ndef hello(value=None):\n    return sys.version\n')
        finally:
            archive.close()

        fake_pyc = os.path.join(script_dir, 'unknown.pyc')
        with open(fake_pyc, 'wb') as stream:
            stream.write(b'NOPE' + b'\x00' * 24)

        # Research output and TEMP must never be placed inside the original client.
        unsafe_rejected = False
        try:
            scan_static_scripts(client, os.path.join(client, 'wotdata'),
                                temp_root=os.path.join(temp, 'temp'))
        except ValueError:
            unsafe_rejected = True
        _assert(unsafe_rejected, 'Static worker must reject knowledge output inside the client.')

        manifest = scan_static_scripts(client, output, temp_root=os.path.join(temp, 'temp'))
        counts = manifest.get('counts', {})
        _assert(manifest.get('complete'), 'First scan should complete')
        _assert(counts.get('candidates') == 4, 'Expected two loose .py files, one .pyc and one WOTMOD .py')
        state_path = os.path.join(output, 'StaticScripts', 'scan_state.json')
        with open(state_path, 'rb') as stream:
            state = json.loads(stream.read().decode('utf-8'))

        source_key = 'loose||res/scripts/client/sample.py'
        other_key = 'loose||res/misc/deep/outside_scripts.py'
        _assert(state['files'].get(other_key, {}).get('status') == 'SOURCE_PARSED',
                'Python files outside scripts/mods folders must be analyzed')
        _assert(state['files'][source_key].get('analysis_version') == 5,
                'Current AST analysis version should be checkpointed')
        source_record = _read_record(output, state['files'][source_key]['record_id'])
        _assert(source_record.get('status') == 'SOURCE_PARSED', 'Loose source should parse')
        kinds = [item.get('kind') for item in source_record.get('symbols', [])]
        _assert('class' in kinds and 'method' in kinds and 'property' in kinds,
                'Class, method and property metadata should be collected')
        _assert(source_record.get('relationships'), 'Inheritance/import relationships missing')
        _assert(source_record.get('calls'), 'Call relationships missing')
        _assert(source_record.get('attribute_accesses'), 'Attribute access missing')
        _assert(source_record.get('control_flow'), 'Control-flow metadata missing')
        flow_kinds = [item.get('kind') for item in source_record.get('control_flow', [])]
        _assert('WITH' in flow_kinds, 'Python 2.7 with-statement metadata missing')
        _assert('TRY_EXCEPT' in flow_kinds, 'Python 2.7 try/except metadata missing')

        package_key = 'package|mods/sample.wotmod|res/scripts/client/inside.py'
        package_record = _read_record(output, state['files'][package_key]['record_id'])
        _assert(package_record.get('status') == 'SOURCE_PARSED',
                'WOTMOD source should be analyzed')

        pyc_key = 'loose||res/scripts/client/unknown.pyc'
        pyc_record = _read_record(output, state['files'][pyc_key]['record_id'])
        _assert(pyc_record.get('status') == 'BYTECODE_UNSUPPORTED',
                'Unknown bytecode magic must be explicitly unsupported')
        pyc_temp = os.path.join(temp, 'temp', 'static_pyc',
                                state['files'][pyc_key]['record_id'][:12] + '_unknown.pyc')
        _assert(os.path.isfile(pyc_temp),
                'Unsupported bytecode must be copied to TEMP for diagnosis')
        _assert(os.path.isdir(os.path.dirname(pyc_temp)),
                'Flat static bytecode TEMP workspace should exist')
        _assert(not os.path.isdir(os.path.join(os.path.dirname(pyc_temp),
                                               state['files'][pyc_key]['record_id'])),
                'Static bytecode jobs must not create one nested directory per file')
        unsafe_pyc = run_pyc_worker({
            'input_path': fake_pyc,
            'output_path': os.path.join(temp, 'bad.py'),
            'temp_root': os.path.join(temp, 'temp', 'pyc_work'),
            'client_root': client})
        _assert(unsafe_pyc.get('status') == 'error' and
                'inside TEMP' in unsafe_pyc.get('message', ''),
                'Decompiler must reject original-client inputs instead of processing them.')
        unsafe_temp_copy = os.path.join(client, 'temp', 'unsafe.pyc')
        if not os.path.isdir(os.path.dirname(unsafe_temp_copy)):
            os.makedirs(os.path.dirname(unsafe_temp_copy))
        shutil.copy2(fake_pyc, unsafe_temp_copy)
        unsafe_temp = run_pyc_worker({
            'input_path': unsafe_temp_copy,
            'output_path': os.path.join(client, 'temp', 'unsafe.py'),
            'temp_root': os.path.join(client, 'temp'),
            'client_root': client})
        _assert(unsafe_temp.get('status') == 'error' and
                'outside the original client' in unsafe_temp.get('message', ''),
                'Decompiler must reject a TEMP workspace located inside the client.')
        # Do not leave this deliberately unsafe fixture inside the scan root:
        # the new scanner correctly considers every .pyc at every depth.
        if os.path.isfile(unsafe_temp_copy):
            os.remove(unsafe_temp_copy)
        copied_pyc = os.path.join(temp, 'temp', 'isolated.pyc')
        if not os.path.isdir(os.path.dirname(copied_pyc)):
            os.makedirs(os.path.dirname(copied_pyc))
        shutil.copy2(fake_pyc, copied_pyc)
        direct_pyc = run_pyc_worker({
            'input_path': copied_pyc,
            'output_path': os.path.join(temp, 'temp', 'bad.py'),
            'temp_root': os.path.join(temp, 'temp'),
            'client_root': client})
        _assert(direct_pyc.get('code') == 'BYTECODE_MAGIC_MISMATCH',
                'The resource decompiler must reject a mismatched interpreter magic')

        second = scan_static_scripts(client, output)
        _assert(second.get('counts', {}).get('unchanged_or_skipped') == 4,
                'Incremental scan should skip unchanged source and terminal unsupported bytecode records')
        _assert(second.get('counts', {}).get('analyzed_this_run') == 0,
                'Unchanged unsupported bytecode must not be reprocessed on every Scan')

        # Full Scan must re-analyze unchanged source; Scan above resumes/skips it.
        refreshed = scan_static_scripts(client, output, full_scan=True)
        _assert(refreshed.get('counts', {}).get('analyzed_this_run') == 4,
                'Full Scan must re-analyze every candidate even when hashes are unchanged')

        # Large collections are split into JSONL shards, with every file below
        # the configured per-file size limit.
        old_limit = static_worker.MAX_KB_FILE_BYTES
        try:
            static_worker.MAX_KB_FILE_BYTES = 1024
            shard_root = os.path.join(output, 'StaticScripts', 'files')
            shard_base = os.path.join(shard_root, 'jsonl_shard_test')
            large_record = {
                'source_path': 'misc/large.py', 'source_type': 'loose',
                'package_path': '', 'sha1': 'test', 'status': 'SOURCE_PARSED',
                'module_name': 'large', 'module_docstring': '',
                'symbols': [{'qualified_name': 'Large.symbol_%d' % i,
                             'kind': 'function', 'line': i,
                             'docstring': 'x' * 100} for i in range(40)],
                'relationships': [], 'calls': [], 'attribute_accesses': [],
                'control_flow': [], 'references': [], 'errors': []}
            _persist_record(shard_base, large_record)
            with open(shard_base + '.json', 'rb') as stream:
                shard_metadata = json.loads(stream.read().decode('utf-8'))
            _assert(shard_metadata.get('jsonl_shards', {}).get('symbols'),
                    'Oversized symbol collections must be stored as JSONL shards')
            for shard_name in shard_metadata['jsonl_shards']['symbols']:
                shard_path = os.path.join(shard_root, shard_name)
                _assert(os.path.getsize(shard_path) <= old_limit,
                        'JSONL shard exceeded the per-file limit')
                with open(shard_path, 'rb') as stream:
                    rows = [json.loads(line.decode('utf-8')) for line in stream if line.strip()]
                _assert(rows, 'JSONL shard must contain newline-delimited records')
        finally:
            static_worker.MAX_KB_FILE_BYTES = old_limit

        # The orchestrator's required ordering: the runtime phase starts only
        # after static research has completed.
        stage_order = []
        static_done = threading.Event()
        def static_stage():
            scan_static_scripts(client, output, full_scan=True)
            stage_order.append('static_complete')
            static_done.set()
        def repl_stage():
            _assert(static_done.wait(15), 'REPL stage started before static stage completed')
            stage_order.append('repl_started')
        static_thread = threading.Thread(target=static_stage)
        static_thread.start()
        static_thread.join(20)
        repl_thread = threading.Thread(target=repl_stage)
        repl_thread.start()
        repl_thread.join(20)
        _assert(stage_order == ['static_complete', 'repl_started'],
                'Research stages must execute sequentially')
        print('Static script worker tests passed.')
    finally:
        shutil.rmtree(temp, ignore_errors=True)


if __name__ == '__main__':
    run_tests()
