# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import tempfile

from wotdata_store import WotDataStore, _read_bounded


def _read(path):
    with open(path, 'rb') as stream:
        return json.loads(stream.read().decode('utf-8'))


def run():
    root = tempfile.mkdtemp(prefix='wotdata_test_')
    try:
        store = WotDataStore(root)

        # Error reporting is append-only and must not hydrate a potentially
        # huge ResearchErrors collection into memory.
        diagnostic_path = store.save_error_record(
            'TEST', 'diagnostic_target', 'simulated diagnostic')
        assert diagnostic_path.replace('\\', '/').startswith(
            '_system/diagnostics/research_errors.')
        diagnostic_full_path = os.path.join(root, *diagnostic_path.split('/'))
        diagnostic_rows = [json.loads(line.decode('utf-8'))
                           for line in open(diagnostic_full_path, 'rb')
                           if line.strip()]
        assert diagnostic_rows[-1]['category'] == 'TEST'
        assert diagnostic_rows[-1]['target'] == 'diagnostic_target'
        assert diagnostic_rows[-1]['error'] == 'simulated diagnostic'

        # Python 2.7 on a 32-bit process must not preallocate the full
        # 99 MiB safety limit when the actual JSON/JSONL file is much smaller.
        bounded_path = os.path.join(root, 'bounded-read.bin')
        bounded_payload = b'x' * (3 * 1024 * 1024 + 17)
        with open(bounded_path, 'wb') as stream:
            stream.write(bounded_payload)
        assert _read_bounded(bounded_path, len(bounded_payload)) == bounded_payload
        try:
            _read_bounded(bounded_path, len(bounded_payload) - 1)
            raise AssertionError('oversized bounded read was accepted')
        except ValueError:
            pass
        os.remove(bounded_path)
        first = {
            'module': 'TestModule',
            'path': 'scripts/test_module.pyc',
            'truncated': True,
            'objects': [{
                'qualified_name': 'TestModule.Example',
                'name': 'Example',
                'kind': 'class',
                'module': 'TestModule',
                'signature': '',
                'doc': 'Test class',
                'attributes': {'attribute_count': 2}
            }],
            'relationships': []
        }
        store.save_runtime_module(first)
        # A truncated module must immediately remain eligible for incremental Scan.
        assert store.module_needs_review('TestModule') is True
        store._module_status_cache['TestModule'] = 'runtime_inspected'
        assert store.module_needs_review('TestModule') is False
        module_folder, json_path, md_path = store._paths('TestModule')
        data = _read(json_path)
        assert len(data['symbols']) == 1
        module_md = open(md_path, 'rb').read()
        assert b'\n## Runtime symbols\n' in module_md
        assert b'\\n' not in module_md
        index_md = open(os.path.join(root, 'index.md'), 'rb').read()
        assert b'\n## Modules\n' in index_md
        assert b'\\n' not in index_md
        index_data = _read(os.path.join(root, 'index.json'))
        test_row = [row for row in index_data['modules'] if row.get('id') == 'TestModule'][0]
        assert test_row['path'] == os.path.relpath(json_path, root).replace('\\\\', '/')
        assert test_row['markdown'] == os.path.relpath(md_path, root).replace('\\\\', '/')
        assert any(task.get('status') == 'pending' for task in data['follow_up_tasks'])

        store.register_external_source(
            'static_python_scripts', 'Static Python Scripts',
            'StaticScripts/manifest.json', 'complete', record_count=123,
            counts={'analyzed_this_run': 100, 'errors': 2},
            description='Static source inventory')
        index_data = _read(os.path.join(root, 'index.json'))
        static_source = [row for row in index_data.get('sources', [])
                         if row.get('id') == 'static_python_scripts'][0]
        assert static_source['record_count'] == 123
        index_md = open(os.path.join(root, 'index.md'), 'rb').read()
        assert b'## Additional research sources' in index_md
        assert b'Static Python Scripts' in index_md

        second = dict(first)
        second['truncated'] = False
        second['objects'] = [dict(first['objects'][0], doc='Updated test documentation')]
        store.save_runtime_module(second)
        data = _read(json_path)
        assert len(data['symbols']) == 1
        assert data['symbols'][0]['doc'] == 'Updated test documentation'
        assert any(task.get('status') == 'completed' for task in data['follow_up_tasks'])

        deferred = {
            'module': 'DeferredModule', 'path': 'scripts/deferred.pyc',
            'truncated': False,
            'objects': [{'qualified_name': 'DeferredModule.Value', 'name': 'Value',
                         'kind': 'constant', 'module': 'DeferredModule',
                         'doc': '', 'attributes': {'value': 1}}],
            'relationships': []
        }
        store.save_runtime_module(deferred, update_index=False)
        interrupted_store = WotDataStore(root)
        index_after_recovery = _read(os.path.join(root, 'index.json'))
        assert any(row.get('id') == 'DeferredModule' for row in index_after_recovery['modules'])
        store.flush_index()
        assert not os.path.exists(os.path.join(root, '_system', 'index_dirty.json'))

        # Python 2 regression: UTF-8 resource paths/extensions and findings
        # must not trigger implicit ASCII decoding while writing Markdown.
        store.save_resource_batch(u'vehicles/русские', [
            {'name': u'машина.dds', 'path': u'vehicles/русские/машина.dds',
             'kind': 'file', 'extension': u'.текст'}
        ], [{'path': u'vehicles/русские/машина.dds',
             'nodes': [{'path': u'/описание', 'value': u'значение — проверка'}],
             'error': ''}])
        resmgr_path = os.path.join(root, 'ResMgr', 'ResMgr.json')
        resmgr = _read(resmgr_path)
        assert any(row.get('path') == u'vehicles/русские/машина.dds' for row in resmgr['resources'])
        resmgr_md = open(os.path.join(root, 'ResMgr', 'ResMgr.md'), 'rb').read()
        assert u'значение'.encode('utf-8') in resmgr_md

        # VFS scans defer expensive index rewrites and flush them in batches.
        store.save_resource_batch(u'vehicles/deferred', [
            {'name': u'пакет.dds', 'path': u'vehicles/deferred/пакет.dds',
             'kind': 'file', 'extension': u'.dds'}
        ], [], update_index=False)
        assert os.path.isfile(os.path.join(root, '_system', 'index_dirty.json'))
        store.flush_index()
        assert not os.path.exists(os.path.join(root, '_system', 'index_dirty.json'))

        # VFS script/native paths are discovery candidates, not proof of
        # loaded state or importability.
        store.save_resource_batch(u'scripts/client', [
            {'name': 'HiddenModule.pyc',
             'path': 'scripts/client/HiddenModule.pyc',
             'kind': 'file', 'extension': '.pyc'},
            {'name': 'native_extension.pyd',
             'path': 'scripts/client/native_extension.pyd',
             'kind': 'file', 'extension': '.pyd'}
        ], [], update_index=False)
        resmgr = _read(resmgr_path)
        candidates = [row for row in resmgr['resources']
                      if row.get('module_candidate')]
        assert any(row.get('path') == 'scripts/client/HiddenModule.pyc' and
                   row.get('module_candidate_status') == 'DISCOVERED_PATH_ONLY' and
                   row.get('module_candidate_type') == 'python_bytecode'
                   for row in candidates)
        assert any(row.get('path') == 'scripts/client/native_extension.pyd' and
                   row.get('module_candidate_type') == 'native_or_extension_binary'
                   for row in candidates)

        store.save_resource_artifact('Resources.model', {
            'id': 'resource-test-001', 'path': 'res/models/example.model',
            'kind': 'decoded_resource', 'extension': '.model',
            'status': 'decoded', 'artifact_path': 'resources/decoded/example.json',
            'source_sha256': 'a' * 64,
            'summary': 'PackedSection decoded and JSON verified.'
        }, update_index=False)
        store.flush_index()
        resource_data = _read(os.path.join(root, 'Resources_model_' +
            __import__('hashlib').sha1('Resources.model').hexdigest()[:8],
            'Resources_model_' + __import__('hashlib').sha1('Resources.model').hexdigest()[:8] + '.json'))
        assert any(row.get('id') == 'resource-test-001' for row in resource_data['resources'])
        resource_md_path = os.path.join(root, 'Resources_model_' +
            __import__('hashlib').sha1('Resources.model').hexdigest()[:8],
            'Resources_model_' + __import__('hashlib').sha1('Resources.model').hexdigest()[:8] + '.md')
        resource_md = open(resource_md_path, 'rb').read()
        assert b'Status: decoded' in resource_md
        assert b'resources/decoded/example.json' in resource_md

        # Oversized runtime module collections are partitioned into JSONL
        # shards and transparently rehydrated before later merges.
        old_limit = store.limit
        store.limit = 2048
        large_module = store._default('LargeModule')
        large_module['symbols'] = [{
            'id': 'LargeModule.symbol_%d' % i,
            'qualified_name': 'LargeModule.symbol_%d' % i,
            'name': 'symbol_%d' % i, 'kind': 'function',
            'module': 'LargeModule', 'signature': '',
            'doc': 'documentation-' + ('x' * 120),
            'attributes': {}, 'evidence': 'STATIC_TEST',
            'verification_status': 'INSPECTED',
            'source': {'type': 'test', 'module': 'LargeModule'}}
            for i in range(40)]
        large_json_path = store._save('LargeModule', large_module, update_index=False)
        large_meta = _read(large_json_path)
        assert large_meta.get('jsonl_shards', {}).get('symbols')
        large_folder = os.path.dirname(large_json_path)
        for shard_name in large_meta['jsonl_shards']['symbols']:
            shard_path = os.path.join(large_folder, shard_name)
            assert os.path.getsize(shard_path) <= 2048
            assert shard_name.endswith('.jsonl')
        store.limit = old_limit
        hydrated = store._read(large_json_path, {})
        assert len(hydrated.get('symbols', [])) == 40
        hydrated['symbols'].append({
            'id': 'LargeModule.symbol_new',
            'qualified_name': 'LargeModule.symbol_new',
            'name': 'symbol_new', 'kind': 'function',
            'module': 'LargeModule', 'signature': '', 'doc': 'new',
            'attributes': {}, 'evidence': 'STATIC_TEST',
            'verification_status': 'INSPECTED',
            'source': {'type': 'test', 'module': 'LargeModule'}})
        store.limit = 2048
        store._save('LargeModule', hydrated, update_index=False)
        store.limit = old_limit
        rehydrated = store._read(large_json_path, {})
        assert len(rehydrated.get('symbols', [])) == 41

        store.save_error_record('TEST', 'selftest', 'expected test diagnostic')
        diagnostics_dir = os.path.join(root, '_system', 'diagnostics')
        error_shards = sorted(
            name for name in os.listdir(diagnostics_dir)
            if name.startswith('research_errors.') and name.endswith('.jsonl'))
        assert error_shards
        diagnostic_rows = []
        for shard_name in error_shards:
            shard_path = os.path.join(diagnostics_dir, shard_name)
            with open(shard_path, 'rb') as stream:
                for raw_line in stream:
                    if raw_line.strip():
                        diagnostic_rows.append(json.loads(raw_line.decode('utf-8')))
        assert any(
            row.get('category') == 'TEST' and
            row.get('target') == 'selftest' and
            'expected test diagnostic' in row.get('error', '')
            for row in diagnostic_rows)

        index_path = os.path.join(root, 'index.json')
        legacy_index = _read(index_path)
        legacy_index['schema_version'] = 1
        legacy_index['markdown_format_version'] = 0
        with open(index_path, 'wb') as stream:
            stream.write(json.dumps(legacy_index, indent=2).encode('utf-8'))
        # Simulate Markdown written by the previous escaped-newline formatter.
        with open(md_path, 'wb') as stream:
            stream.write(b'# Legacy\\\\n\\\\n- Module: TestModule\\\\n')
        os.remove(os.path.join(root, 'ResMgr', 'ResMgr.md'))
        progress_messages = []
        maintenance_store = WotDataStore(
            root, progress_callback=progress_messages.append)
        assert any('WOTDATA_REBUILD_START' in item for item in progress_messages)
        assert any('WOTDATA_REBUILD_DONE' in item for item in progress_messages)
        assert any('WOTDATA_REBUILD_PROGRESS' in item for item in progress_messages)
        index = _read(index_path)
        assert index['schema_version'] == 2
        assert index['markdown_format_version'] == 1
        assert any(row.get('id') == 'static_python_scripts'
                   for row in index.get('sources', []))
        assert os.path.isfile(os.path.join(root, 'ResMgr', 'ResMgr.md'))
        repaired_md = open(md_path, 'rb').read()
        assert b'\\n' not in repaired_md
        assert b'\n## Runtime symbols\n' in repaired_md

        with open(index_path, 'wb') as stream:
            stream.write('{broken-json')
        repair_store = WotDataStore(root)
        index = _read(index_path)
        assert index['schema_version'] == 2
        assert index['counts']['modules'] >= 4

        index = _read(os.path.join(root, 'index.json'))
        assert index['counts']['modules'] >= 3
        assert os.path.isfile(md_path)
        assert os.path.isfile(os.path.join(root, 'ResMgr', 'ResMgr.md'))
        for current, dirs, files in os.walk(root):
            for filename in files:
                assert filename.endswith('.json') or filename.endswith('.md') or filename.endswith('.jsonl'), filename
                assert os.path.getsize(os.path.join(current, filename)) < 99 * 1024 * 1024
        # Runtime module inventory is a snapshot: modules absent from the
        # current sys.modules list (including old custom mods) must disappear.
        store.save_loaded_modules([
            {'name': 'old_custom_mod', 'path': 'C:/WoT/res_mods/old_custom_mod.py',
             'game': True},
            {'name': 'BigWorld', 'path': 'C:/WoT/res/scripts/BigWorld.py',
             'game': True}
        ])
        store.save_loaded_modules([
            {'name': 'BigWorld', 'path': 'C:/WoT/res/scripts/BigWorld.py',
             'game': True}
        ])
        runtime_modules_path = store._paths('runtime.modules')[1]
        runtime_modules = _read(runtime_modules_path)
        assert not any(row.get('name') == 'old_custom_mod'
                       for row in runtime_modules.get('symbols', []))

        # Forbidden BigWorld lifecycle/reset APIs are never persisted.
        store.save_runtime_module({
            'module': 'BigWorld', 'path': 'REPL', 'truncated': False,
            'objects': [
                {'qualified_name': 'BigWorld.quit', 'name': 'quit',
                 'kind': 'function', 'module': 'BigWorld'},
                {'qualified_name': 'BigWorld.player', 'name': 'player',
                 'kind': 'function', 'module': 'BigWorld'}
            ],
            'relationships': [
                {'source_name': 'BigWorld', 'target_name': 'BigWorld.quit',
                 'relation_type': 'REFERENCES'}
            ]
        })
        bigworld_path = store._paths('BigWorld')[1]
        bigworld_data = _read(bigworld_path)
        assert not any(row.get('qualified_name') == 'BigWorld.quit'
                       for row in bigworld_data.get('symbols', []))
        assert any(row.get('qualified_name') == 'BigWorld.player'
                   for row in bigworld_data.get('symbols', []))

        # Runtime baseline records Python/OS metadata and environment names,
        # but never stores environment variable values.
        store.save_runtime_environment({
            'python_version': '2.7.18',
            'platform': 'win32',
            'os_name': 'nt',
            'executable': 'python.exe',
            'loaded_module_count': 42,
            'sys_path': ['res', 'scripts'],
            'builtin_module_names': ['sys', 'os'],
            'environment_variable_names': ['PATH', 'TEMP'],
            'environment_values_collected': False
        })
        runtime_data = _read(store._paths('RuntimeEnvironment')[1])
        runtime_row = runtime_data['findings'][-1]
        assert runtime_row['runtime_environment']['python_version'] == '2.7.18'
        assert 'environment_variable_values' not in runtime_row['runtime_environment']
        assert os.path.isfile(os.path.join(
            root, '00_runtime_environment', '01_python_runtime', 'topic.json'))

        # Parsed entity contracts are stored as structured findings and
        # linked into the network-contract taxonomy.
        store.save_network_contract('scripts/entity_defs/Account.def', {
            'contract_type': 'entity_definition',
            'entity_name': 'Account',
            'parse_status': 'parsed',
            'counts': {'properties': 3, 'interfaces': 1,
                       'client_methods': 2, 'cell_methods': 1,
                       'base_methods': 0},
            'properties': [{'name': 'name', 'fields': {
                'Type': 'STRING', 'Flags': 'BASE_AND_CLIENT',
                'Persistent': 'true', 'DatabaseLength': '96'}}]
        }, 'resources/text/account.txt', 'abc123')
        contract_data = _read(store._paths('NetworkContracts')[1])
        assert any(row.get('contract_analysis', {}).get('entity_name') == 'Account'
                   for row in contract_data.get('findings', []))
        assert os.path.isfile(os.path.join(
            root, '04_network_contracts', '01_entity_definitions', 'topic.json'))

        # Native signature probes retain binding-level TypeError evidence
        # without treating generic exceptions as confirmed signatures.
        store.save_signature_probe({
            'target': 'ResMgr.isFile',
            'classification': 'EXACT_ARGUMENT_COUNT',
            'required_argument_count': 1,
            'raw_message': 'isFile() takes exactly 1 argument (0 given)',
            'verification_status': 'SIGNATURE_CANDIDATE',
            'probe_policy': 'EXPLICIT_READ_ONLY_NATIVE_ALLOWLIST_ZERO_ARGUMENT',
            'traceback_locals_saved': False
        })
        signature_data = _read(store._paths('NativeSignatures')[1])
        assert any(row.get('signature_probe', {}).get('target') == 'ResMgr.isFile'
                   for row in signature_data.get('findings', []))
        assert os.path.isfile(os.path.join(
            root, '01_cpp_core', '09_native_signatures', 'topic.json'))

        # Only client-root mods/res_mods are excluded; nested stock paths remain.
        store.save_resource_batch('scripts', [
            {'name': 'custom.py', 'path': 'mods/custom.py',
             'kind': 'file', 'extension': '.py'},
            {'name': 'stock_mod.py',
             'path': 'scripts/client/gui/mods/stock_mod.py',
             'kind': 'file', 'extension': '.py'}
        ], [])
        resmgr = _read(resmgr_path)
        assert not any(row.get('path') == 'mods/custom.py'
                       for row in resmgr.get('resources', []))
        assert any(row.get('path') == 'scripts/client/gui/mods/stock_mod.py'
                   for row in resmgr.get('resources', []))

        # VFS persistence is incremental: each directory owns replaceable
        # JSONL shards, and a directory update must not hydrate prior shards.
        original_read = store._read
        metadata_read_modes = []

        def tracked_read(path, default, hydrate_jsonl=True):
            if path == resmgr_path:
                metadata_read_modes.append(hydrate_jsonl)
            return original_read(path, default, hydrate_jsonl)

        store._read = tracked_read
        try:
            store.save_resource_batch('scripts', [
                {'name': 'stock_mod.py',
                 'path': 'scripts/client/gui/mods/stock_mod.py',
                 'kind': 'file', 'extension': '.py'},
                {'name': 'second.py', 'path': 'scripts/second.py',
                 'kind': 'file', 'extension': '.py'}
            ], [], update_index=False)
            store.save_resource_batch('scripts/gui', [
                {'name': 'window.xml', 'path': 'scripts/gui/window.xml',
                 'kind': 'file', 'extension': '.xml'}
            ], [], update_index=False)
            store.flush_index()
        finally:
            store._read = original_read
        assert metadata_read_modes
        assert all(mode is False for mode in metadata_read_modes)
        resmgr_meta = store._read(resmgr_path, {}, hydrate_jsonl=False)
        assert resmgr_meta.get('resources') == []
        assert resmgr_meta.get('collection_counts', {}).get('resources') == 3
        assert len(resmgr_meta.get('jsonl_shards', {}).get('resources', [])) == 2
        resmgr = _read(resmgr_path)
        resource_paths = [row.get('path') for row in resmgr.get('resources', [])]
        assert resource_paths.count('scripts/client/gui/mods/stock_mod.py') == 1
        assert 'scripts/second.py' in resource_paths
        assert 'scripts/gui/window.xml' in resource_paths
        assert len(resource_paths) == 3
        resmgr_index_row = next(
            row for row in _read(store.index_json).get('modules', [])
            if row.get('id') == 'ResMgr')
        assert resmgr_index_row.get('resource_count') == 3

        store.save_resource_batch('scripts', [
            {'name': 'replacement.py', 'path': 'scripts/replacement.py',
             'kind': 'file', 'extension': '.py'}
        ], [], update_index=False)
        resmgr_meta = store._read(resmgr_path, {}, hydrate_jsonl=False)
        assert resmgr_meta.get('collection_counts', {}).get('resources') == 2
        resmgr = _read(resmgr_path)
        resource_paths = [row.get('path') for row in resmgr.get('resources', [])]
        assert 'scripts/second.py' not in resource_paths
        assert 'scripts/replacement.py' in resource_paths
        assert 'scripts/gui/window.xml' in resource_paths
        assert len(resource_paths) == 2

        # A failed directory request must not replace a previous successful
        # snapshot with a partial or empty response.
        store.save_resource_batch('scripts', [
            {'name': 'untrusted.py', 'path': 'scripts/untrusted.py',
             'kind': 'file', 'extension': '.py'}
        ], [], error='simulated REPL read failure', update_index=False)
        resmgr = _read(resmgr_path)
        resource_paths = [row.get('path') for row in resmgr.get('resources', [])]
        assert 'scripts/replacement.py' in resource_paths
        assert 'scripts/untrusted.py' not in resource_paths
        assert len(resource_paths) == 2

        # Generic resource decoding must not retain Python code artifacts;
        # Python source and bytecode belong exclusively to filtered AST analysis.
        store.save_resource_artifact('Resources.py.test', {
            'path': 'scripts/client/example.py', 'extension': '.py',
            'status': 'inspected'
        })
        store.save_resource_artifact('Resources.pyc.test', {
            'path': 'scripts/client/example.pyc', 'extension': '.pyc',
            'status': 'inspected'
        })
        store.purge_resource_extensions(['.py', '.pyc'])
        assert not os.path.exists(store._paths('Resources.py.test')[1])
        assert not os.path.exists(store._paths('Resources.pyc.test')[1])
        index_after_purge = _read(store.index_json)
        assert not any((row.get('id') or '').startswith(
                           ('Resources.py.', 'Resources.pyc.'))
                       for row in index_after_purge.get('modules', []))

        print('PASS: JSON/Markdown/JSONL store, merge, evidence, diagnostics and 99 MiB policy')
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == '__main__':
    run()
