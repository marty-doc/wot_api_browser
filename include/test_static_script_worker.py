# -*- coding: utf-8 -*-
from __future__ import print_function

import hashlib
import json
import os
import shutil
import tempfile
import threading
import zipfile

import static_script_worker as static_worker
from research_exclusions import is_excluded_vfs_path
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
        _assert(_candidate('assets/module.pyc'), 'Python 2.7 bytecode files must be static research candidates')
        _assert(not _candidate('assets/module.xml'), 'Non-Python files must not be parsed as Python')
        _assert(is_excluded_vfs_path('mods/custom/file.py'),
                'The client-root mods namespace must be excluded')
        _assert(is_excluded_vfs_path('RES_MODS/1.0/file.pyc'),
                'The client-root res_mods namespace must be excluded case-insensitively')
        _assert(is_excluded_vfs_path('.\\\\mods\\\\custom\\\\file.py'),
                'Windows and dot-prefixed client-root mod paths must be excluded')
        _assert(is_excluded_vfs_path('../mods/custom/file.py'),
                'Parent-traversal paths must be rejected before indexing')
        _assert(not is_excluded_vfs_path('scripts/client/gui/mods/file.py'),
                'A nested stock scripts/client/gui/mods path must remain in scope')

        decompile_root = os.path.join(temp, 'decompiled_res')
        decompiled_bytes = b'# Decompiled from Python 2.7 bytecode\nvalue = 42\\n'
        retained = static_worker._retain_decompiled_source(
            decompile_root, 'scripts/client/sample.pyc', decompiled_bytes)
        _assert(retained.get('status') == 'saved',
                'Successful .pyc decompilation must be persisted as a .py file')
        retained_path = os.path.join(
            decompile_root, *retained.get('path').split('/'))
        _assert(os.path.isfile(retained_path),
                'Retained decompiled Python source must exist under project res')
        repeated = static_worker._retain_decompiled_source(
            decompile_root, 'scripts/client/sample.pyc', decompiled_bytes)
        _assert(repeated.get('status') == 'already_present',
                'Repeated decompilation must reuse identical retained source')
        conflict_source = os.path.join(
            decompile_root, 'scripts', 'client', 'conflict.py')
        if not os.path.isdir(os.path.dirname(conflict_source)):
            os.makedirs(os.path.dirname(conflict_source))
        with open(conflict_source, 'wb') as stream:
            stream.write(b'original source\\n')
        conflict = static_worker._retain_decompiled_source(
            decompile_root, 'scripts/client/conflict.pyc', decompiled_bytes)
        _assert(conflict.get('status') == 'saved' and
                conflict.get('path').endswith('.decompiled.py'),
                'Decompilation must not overwrite a different existing .py source')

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
            'import BigWorld as BW\n'
            'BW.quit()\n'
            'quit_alias = BW.quit\n'
            'quit_alias()\n'
            'from BigWorld import disconnect as disconnect_client\n'
            'disconnect_client()\n'
            'class Unrelated(object):\n'
            '    def quit(self):\n'
            '        return True\n'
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
        bigworld_path = os.path.join(script_dir, 'BigWorld.py')
        bigworld_source = (
            'def quit():\n    return must_not_be_studied()\n'
            'def restartGame():\n    return must_not_be_studied()\n'
            'def disconnect():\n    return must_not_be_studied()\n'
            'def resetEntityManager():\n    return must_not_be_studied()\n'
            'def clearAllSpaces():\n    return must_not_be_studied()\n'
            'def player():\n    return True\n')
        with open(bigworld_path, 'wb') as stream:
            stream.write(bigworld_source.encode('utf-8'))

        # A Python file outside any scripts/mods folder must still be scanned
        # because the selected source root is the complete res tree.
        other_dir = os.path.join(client, 'res', 'misc', 'deep')
        os.makedirs(other_dir)
        other_source = os.path.join(other_dir, 'outside_scripts.py')
        with open(other_source, 'wb') as stream:
            stream.write(b'def outside_marker():\n    return True\n')

        # Exported project-res scripts and their original PKG members may
        # represent the same logical source. The loose copy is canonical.
        duplicate_source = os.path.join(script_dir, 'inside.py')
        duplicate_text = 'def package_marker():\n    return True\n'
        with open(duplicate_source, 'wb') as stream:
            stream.write(duplicate_text.encode('utf-8'))
        duplicate_pyc = os.path.join(script_dir, 'inside.pyc')
        with open(duplicate_pyc, 'wb') as stream:
            stream.write(b'PY27' + b'\x00' * 24)

        package_path = os.path.join(client, 'res', 'packages', 'sample.wotmod')
        package_dir = os.path.dirname(package_path)
        if not os.path.isdir(package_dir):
            os.makedirs(package_dir)
        archive = zipfile.ZipFile(package_path, 'w', zipfile.ZIP_DEFLATED)
        try:
            archive.writestr('res/scripts/client/inside.py',
                             'import sys\n\ndef hello(value=None):\n    return sys.version\n')
        finally:
            archive.close()

        package_source = os.path.join(package_dir, 'sample.pkg')
        package_archive = zipfile.ZipFile(package_source, 'w', zipfile.ZIP_DEFLATED)
        try:
            package_archive.writestr('res/scripts/client/inside.py',
                                     'def package_marker():\n    return True\n')
            package_archive.writestr('mods/custom/ignored.py',
                                     'def must_not_be_scanned():\n    return True\n')
            package_archive.writestr('res_mods/custom/ignored_res_mod.py',
                                     'def must_not_be_scanned_either():\n    return True\n')
        finally:
            package_archive.close()



        fake_pyc = os.path.join(script_dir, 'unknown.pyc')
        with open(fake_pyc, 'wb') as stream:
            stream.write(b'NOPE' + b'\x00' * 24)

        res_root = os.path.join(client, 'res')
        for excluded_root in ('mods', 'res_mods'):
            excluded_dir = os.path.join(res_root, excluded_root)
            os.makedirs(excluded_dir)
            with open(os.path.join(excluded_dir, 'ignored.py'), 'wb') as stream:
                stream.write(b'def custom_mod_must_not_be_scanned():\n    return True\n')

        # Research output and TEMP must never be placed inside the scanned res tree.
        unsafe_rejected = False
        try:
            scan_static_scripts(res_root, os.path.join(res_root, 'wotdata'),
                                temp_root=os.path.join(temp, 'temp'))
        except ValueError:
            unsafe_rejected = True
        _assert(unsafe_rejected, 'Static worker must reject knowledge output inside the client.')

        original_decompile = static_worker._decompile_pyc
        def fake_decompile(raw, work_root, record_id, client_root, relative):
            if relative.lower().endswith('inside.pyc'):
                return ({
                    'status': 'decompiled', 'code': 'TEST_DECOMPILED',
                    'input_path': '', 'output_path': ''
                }, duplicate_text.encode('utf-8'))
            return original_decompile(
                raw, work_root, record_id, client_root, relative)
        static_worker._decompile_pyc = fake_decompile
        scan_order = []
        def record_scan_order(done, total, current, analyzed, skipped, errors):
            path = current.replace(chr(92), '/').lstrip('/')
            if path.lower().startswith('res/'):
                path = path[4:]
            scan_order.append(path)
        try:
            manifest = scan_static_scripts(
                res_root, output, temp_root=os.path.join(temp, 'temp'),
                progress_callback=record_scan_order)
        finally:
            static_worker._decompile_pyc = original_decompile
        counts = manifest.get('counts', {})
        _assert(manifest.get('complete'), 'First scan should complete')
        _assert(counts.get('candidates') == 7, 'Loose .py/.pyc and .pkg Python members must be scanned; mods/res_mods and .wotmod must be excluded')
        _assert(counts.get('deduplicated_sources') == 2, 'Identical loose/PKG copies and matching decompiled .py/.pyc representations must be analyzed once')
        scope_order = [0 if path.startswith('scripts/') else 1 for path in scan_order]
        _assert(scope_order == sorted(scope_order),
                'The complete scripts source tree must be researched before other res Python files')
        for scope in (0, 1):
            depths = [len([part for part in path.split('/') if part])
                      for path in scan_order
                      if (0 if path.startswith('scripts/') else 1) == scope]
            _assert(depths == sorted(depths),
                    'Every directory level must be completed before descending; scope=%d order=%r' % (scope, depths))
        state_path = os.path.join(output, 'StaticScripts', 'scan_state.json')
        with open(state_path, 'rb') as stream:
            state = json.loads(stream.read().decode('utf-8'))

        # Simulate a legacy record created before mods/res_mods exclusions.
        legacy_key = 'loose||mods/legacy.py'
        legacy_id = hashlib.sha1(legacy_key.encode('utf-8')).hexdigest()
        files_root = os.path.join(output, 'StaticScripts', 'files')
        legacy_base = os.path.join(files_root, legacy_id)
        with open(legacy_base + '.json', 'wb') as stream:
            stream.write(b'{"status":"SOURCE_PARSED"}')
        with open(legacy_base + '.md', 'wb') as stream:
            stream.write(b'legacy custom mod record')
        state['files'][legacy_key] = {
            'record_id': legacy_id, 'status': 'SOURCE_PARSED',
            'source_type': 'loose', 'source_path': 'mods/legacy.py'
        }
        with open(state_path, 'wb') as stream:
            stream.write(json.dumps(state, sort_keys=True).encode('utf-8'))
        scan_static_scripts(res_root, output, temp_root=os.path.join(temp, 'temp'))
        with open(state_path, 'rb') as stream:
            state = json.loads(stream.read().decode('utf-8'))
        _assert(legacy_key not in state['files'] and
                not os.path.exists(legacy_base + '.json') and
                not os.path.exists(legacy_base + '.md'),
                'Legacy static records from client mods/res_mods must be purged')

        source_key = 'loose||scripts/client/sample.py'
        other_key = 'loose||misc/deep/outside_scripts.py'
        _assert(state['files'].get(other_key, {}).get('status') == 'SOURCE_PARSED',
                'Python files outside scripts/mods folders must be analyzed')
        _assert(not any(key.startswith(('loose||mods/', 'loose||res_mods/'))
                        for key in state['files']),
                'Client-root mods and res_mods must be excluded from static scanning')
        _assert(state['files'][source_key].get('analysis_version') == static_worker.ANALYSIS_VERSION,
                'Current AST analysis version should be checkpointed')
        source_record = _read_record(output, state['files'][source_key]['record_id'])
        _assert(source_record.get('status') == 'SOURCE_PARSED', 'Loose source should parse')
        kinds = [item.get('kind') for item in source_record.get('symbols', [])]
        _assert('class' in kinds and 'method' in kinds and 'property' in kinds,
                'Class, method and property metadata should be collected')
        _assert(any(item.get('qualified_name', '') == 'Unrelated.quit' or
                        item.get('qualified_name', '').endswith('.Unrelated.quit')
                    for item in source_record.get('symbols', [])),
                'An unrelated method named quit must not be mistaken for BigWorld.quit')
        _assert(source_record.get('relationships'), 'Inheritance/import relationships missing')
        _assert(source_record.get('calls'), 'Call relationships missing')
        _assert(source_record.get('attribute_accesses'), 'Attribute access missing')
        _assert(source_record.get('control_flow'), 'Control-flow metadata missing')
        bigworld_key = 'loose||scripts/client/BigWorld.py'
        bigworld_record = _read_record(
            output, state['files'][bigworld_key]['record_id'])
        bigworld_text = json.dumps(bigworld_record, sort_keys=True).lower()
        _assert('player' in bigworld_text,
                'Safe BigWorld.player metadata should remain discoverable')
        for forbidden_name in ('quit', 'restartgame', 'disconnect',
                                'resetentitymanager', 'clearallspaces'):
            _assert(forbidden_name not in bigworld_text,
                    'Forbidden BigWorld function definitions and bodies must not be studied')
        forbidden_text = json.dumps(source_record, sort_keys=True).lower()
        _assert('bigworld.quit' not in forbidden_text and
                'quit_alias' not in forbidden_text and
                'disconnect_client' not in forbidden_text,
                'Forbidden BigWorld APIs and their aliases must be omitted from static findings')
        flow_kinds = [item.get('kind') for item in source_record.get('control_flow', [])]
        _assert('WITH' in flow_kinds, 'Python 2.7 with-statement metadata missing')
        _assert('TRY_EXCEPT' in flow_kinds, 'Python 2.7 try/except metadata missing')

        pyc_key = 'loose||scripts/client/unknown.pyc'
        package_key = 'package|packages/sample.pkg|res/scripts/client/inside.py'
        loose_duplicate_key = 'loose||scripts/client/inside.py'
        _assert(state['files'].get(package_key, {}).get('status') == 'DUPLICATE_CONTENT',
                'An identical PKG copy must be retained as an alias, not parsed twice')
        _assert(state['files'].get(package_key, {}).get('record_id') ==
                state['files'].get(loose_duplicate_key, {}).get('record_id'),
                'Duplicate source aliases must point to the canonical loose source record')
        cross_extension_key = 'loose||scripts/client/inside.pyc'
        _assert(state['files'].get(cross_extension_key, {}).get('status') ==
                'DUPLICATE_DECOMPILED_SOURCE',
                'A .pyc that decompiles to the same logical .py source must not create a second analysis record')
        _assert(state['files'].get(cross_extension_key, {}).get('record_id') ==
                state['files'].get(loose_duplicate_key, {}).get('record_id'),
                'Cross-extension aliases must point to the canonical source record')
        _assert(state['files'].get(pyc_key, {}).get('status') == 'BYTECODE_UNSUPPORTED',
                'Unsupported Python bytecode must be recorded as an explicit diagnostic')
        _assert(not any('ignored.py' in key for key in state['files']),
                'mods/res_mods and package members rooted there must be excluded')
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
        # The scanner inventories bytecode but the on-demand worker still enforces TEMP-only decoding.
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

        second = scan_static_scripts(res_root, output)
        second_counts = second.get('counts', {})
        _assert(second_counts.get('unchanged_or_skipped') ==
                second_counts.get('candidates') and
                second_counts.get('analyzed_this_run') == 0,
                'Incremental scan should skip every unchanged source/package candidate; counts=%r' %
                (second_counts,))
        _assert(second.get('counts', {}).get('analyzed_this_run') == 0,
                'Unchanged .py source must not be reprocessed on every Scan')

        # Full Scan must re-analyze unchanged source; Scan above resumes/skips it.
        refreshed = scan_static_scripts(res_root, output, full_scan=True)
        refreshed_counts = refreshed.get('counts', {})
        _assert(refreshed_counts.get('analyzed_this_run', 0) +
                refreshed_counts.get('deduplicated_sources', 0) ==
                refreshed_counts.get('candidates', 0),
                'Full Scan must re-analyze every unique Python source while retaining duplicate aliases; counts=%r' %
                (refreshed_counts,))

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
                _assert(os.path.getsize(shard_path) <= 1024,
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
            scan_static_scripts(res_root, output, full_scan=True)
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
