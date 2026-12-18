# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import tempfile
import unittest

from research_graph import ResearchGraph


class ResearchGraphTests(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='wot_graph_test_')
        self.graph = ResearchGraph(self.root)

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def test_breadth_first_layers_and_evidence(self):
        self.graph.add_node('module:A', 'A', 'module', 'runtime', 'INSPECTED')
        self.graph.add_edge('root:runtime', 'module:A', 'CONTAINS',
                            'sys.modules inventory', source='REPL')
        self.graph.add_node('module:B', 'B', 'module', 'runtime', 'REFERENCED_NOT_VERIFIED')
        self.graph.add_edge('module:A', 'module:B', 'IMPORTS',
                            'A namespace contains module B', source='REPL')
        self.graph.add_node('symbol:A.run', 'run', 'function', 'runtime', 'INSPECTED')
        self.graph.add_edge('module:A', 'symbol:A.run', 'EXPOSES',
                            'Module namespace member', source='REPL')
        index = self.graph.rebuild_layers()
        self.assertGreaterEqual(index['node_count'], 9)
        self.assertEqual(index['edge_count'], 3)
        layer_files = dict((row['level'], row['file']) for row in index['layers'])
        rows = self.graph.read_layer(layer_files[1])
        self.assertTrue(any(row.get('source_id') == 'module:A' for row in rows))
        rows = self.graph.read_layer(layer_files[2])
        self.assertTrue(any(row.get('source_id') == 'module:B' for row in rows))
        node = [row for row in rows if row.get('source_id') == 'module:B'][0]
        self.assertEqual(node['status'], 'REFERENCED_NOT_VERIFIED')
        self.assertEqual(node['incoming'][0]['relation_type'], 'IMPORTS')

    def test_wotdata_store_ingests_repl_and_vfs_evidence(self):
        from wotdata_store import WotDataStore
        store = WotDataStore(self.root)
        store.save_loaded_modules([
            {'name': 'BigWorld', 'path': '<built-in>'}
        ])
        store.save_runtime_module({
            'module': 'BigWorld', 'path': '<built-in>',
            'objects': [{
                'qualified_name': 'BigWorld.player',
                'name': 'player', 'kind': 'function',
                'signature': 'player()',
                'doc': 'Return the current player object.',
                'verification_status': 'INSPECTED'
            }],
            'relationships': [{
                'source_name': 'BigWorld',
                'target_name': 'BigWorld.player',
                'relation_type': 'EXPOSES',
                'evidence': 'Module namespace inventory'
            }],
            'truncated': False
        }, update_index=False)
        store.save_resource_batch('', [
            {'path': 'scripts', 'name': 'scripts', 'kind': 'directory',
             'extension': ''}
        ], update_index=False)
        store.save_resource_batch('scripts', [
            {'path': 'scripts/client', 'name': 'client',
             'kind': 'directory', 'extension': ''}
        ], update_index=False)
        store.save_resource_batch('scripts/client', [
            {'path': 'scripts/client/Vehicle.pyc', 'name': 'Vehicle.pyc',
             'kind': 'file', 'extension': '.pyc'}
        ], update_index=False)
        store.save_network_contract(
            'scripts/entities.xml',
            {'contract_type': 'entity_registry',
             'entity_name': 'ClientServerEntities',
             'parse_status': 'parsed',
             'counts': {'entries': 3, 'tags': 1}},
            source_artifact='TEMP/entities.xml',
            source_sha256='abc123')
        store.save_resource_artifact(
            'Models',
            {'path': 'scripts/client/Vehicle.model',
             'extension': '.model', 'status': 'decoded',
             'summary': 'Decoded model metadata'})
        store.save_error_record(
            'REPL_MODULE', 'BigWorld', 'Controlled test error record')
        store.save_signature_probe({
            'target': 'ResMgr.readDirectory',
            'classification': 'DOC_SIGNATURE_AVAILABLE',
            'verification_status': 'DOC_SIGNATURE_AVAILABLE',
            'doc': 'readDirectory(path)'
        })
        index = store.finalize_research_graph()
        self.assertGreaterEqual(index['edge_count'], 6)
        edges = list(store.research_graph.edges.values())
        pairs = set((row['source_id'], row['target_id']) for row in edges)
        self.assertIn(('root:runtime', 'runtime.module:BigWorld'), pairs)
        self.assertIn(('root:vfs', 'vfs.path:scripts'), pairs)
        self.assertIn(('vfs.path:scripts', 'vfs.path:scripts/client'), pairs)
        self.assertIn(('vfs.path:scripts/client',
                       'vfs.path:scripts/client/Vehicle.pyc'), pairs)
        self.assertIn(('root:api', 'api.symbol:ResMgr.readDirectory'), pairs)
        self.assertTrue(any(
            row.get('kind') == 'research_error' and row.get('status') == 'ERROR'
            for row in store.research_graph.nodes.values()))
        self.assertTrue(any(
            row.get('source_id') == 'runtime.module:BigWorld' and
            row.get('relation_type') == 'HAS_ERROR'
            for row in edges))
        self.assertTrue(any(
            source == 'root:contracts' and target.startswith('contract:scripts/entities.xml|')
            and relation == 'CONTAINS'
            for source, target, relation in
                ((row['source_id'], row['target_id'], row['relation_type'])
                 for row in edges)))
        self.assertIn(('root:resources',
                       'resource.artifact:scripts/client/Vehicle.model',
                       'CONTAINS'), set((row['source_id'], row['target_id'],
                                         row['relation_type']) for row in edges))
        self.assertIn(('vfs.path:scripts/client/Vehicle.model',
                       'resource.artifact:scripts/client/Vehicle.model',
                       'DECODES'), set((row['source_id'], row['target_id'],
                                        row['relation_type']) for row in edges))
        levels = dict((row['level'], row['node_count'])
                      for row in index['layers'])
        self.assertTrue(levels.get(1, 0) >= 2)

    def test_layer_barrier_reports_sibling_completion_and_frontier(self):
        self.graph.add_node('module:A', 'A', 'module', 'runtime', 'INSPECTED')
        self.graph.add_edge('root:runtime', 'module:A', 'CONTAINS',
                            'runtime module inventory', source='REPL')
        self.graph.add_node('module:B', 'B', 'module', 'runtime', 'DISCOVERED')
        self.graph.add_edge('root:runtime', 'module:B', 'CONTAINS',
                            'runtime module inventory', source='REPL')
        self.graph.add_node('symbol:A.run', 'run', 'function', 'runtime', 'DISCOVERED')
        self.graph.add_edge('module:A', 'symbol:A.run', 'EXPOSES',
                            'module namespace inspection', source='REPL')
        index = self.graph.rebuild_layers()
        layers = dict((row['level'], row) for row in index['layers'])
        self.assertEqual(layers[1]['node_count'], 2)
        self.assertEqual(layers[1]['pending_count'], 1)
        self.assertEqual(layers[1]['state'], 'IN_PROGRESS')
        self.assertEqual(index['next_open_level'], 1)
        self.assertEqual(index['deepest_complete_level'], 0)
        self.graph.add_node('module:B', 'B', 'module', 'runtime', 'INSPECTED')
        self.graph.add_node('symbol:A.run', 'run', 'function', 'runtime', 'INSPECTED')
        index = self.graph.rebuild_layers()
        layers = dict((row['level'], row) for row in index['layers'])
        self.assertEqual(layers[1]['state'], 'COMPLETE')
        self.assertEqual(layers[2]['state'], 'COMPLETE')
        self.assertIsNone(index['next_open_level'])
        self.assertEqual(index['deepest_complete_level'], 2)

    def test_superseded_snapshot_links_are_not_active(self):
        self.graph.add_node('vfs.path:old', 'old', 'vfs_directory', 'vfs')
        self.graph.add_edge('root:vfs', 'vfs.path:old', 'CONTAINS',
                            'first directory snapshot', source='live_REPL')
        self.graph.supersede_outgoing('root:vfs', ['CONTAINS'])
        self.assertEqual(self.graph.outgoing_edges('root:vfs'), [])
        self.assertEqual(
            self.graph.outgoing_edges('root:vfs', include_superseded=True)[0]['status'],
            'SUPERSEDED')
        self.assertEqual(self.graph.incoming_edges('vfs.path:old'), [])
        self.assertEqual(
            self.graph.incoming_edges(
                'vfs.path:old', include_superseded=True)[0]['status'],
            'SUPERSEDED')
        self.graph.add_edge('root:vfs', 'vfs.path:new', 'CONTAINS',
                            'second directory snapshot', source='live_REPL')
        index = self.graph.rebuild_layers()
        self.assertEqual(index['edge_count'], 1)
        self.assertEqual(
            self.graph.nodes[self.graph.node_id('vfs.path:old')]['source_id'],
            'vfs.path:old')

    def test_runtime_builtin_paths_and_import_hooks_are_joined(self):
        from wotdata_store import WotDataStore
        store = WotDataStore(self.root)
        store.save_loaded_modules([{'name': 'sys', 'path': '<built-in>'}])
        store.save_runtime_environment({
            'python_version': '2.7.18',
            'platform': 'win32',
            'os_name': 'nt',
            'executable': 'WorldOfTanks.exe',
            'machine': 'x86',
            'architecture': '32bit',
            'loaded_module_count': 1,
            'environment_variable_names': [],
            'builtin_module_names': ['sys', '_ast'],
            'sys_path': ['scripts/client'],
            'sys_meta_path': [],
            'sys_path_hooks': [{
                'index': 0, 'type': 'ResMgr.ResMgrImportHook',
                'doc': 'Resource manager import hook'
            }]
        })
        store.save_resource_batch('', [
            {'path': 'scripts', 'name': 'scripts',
             'kind': 'directory', 'extension': ''}
        ], update_index=False)
        store.save_resource_batch('scripts', [
            {'path': 'scripts/client', 'name': 'client',
             'kind': 'directory', 'extension': ''}
        ], update_index=False)
        store.finalize_research_graph()
        graph = store.research_graph
        self.assertEqual(
            graph.nodes[graph.node_id('runtime.builtin_module:sys')]['status'],
            'BUILTIN_LOADED')
        self.assertEqual(
            graph.nodes[graph.node_id('runtime.builtin_module:_ast')]['status'],
            'NOT_LOADED_AT_SCAN')
        pairs = set((row['source_id'], row['target_id'],
                     row['relation_type']) for row in graph.edges.values()
                    if row.get('status') != 'SUPERSEDED')
        self.assertIn(('runtime.search_path:0000:scripts/client',
                       'vfs.path:scripts/client', 'REFERENCES'), pairs)
        self.assertIn(('runtime.importer_registry:sys.path_hooks',
                       'runtime.import_hook:sys.path_hooks:0000:ResMgr.ResMgrImportHook',
                       'CONTAINS'), pairs)
        self.assertIn(('runtime.import_hook:sys.path_hooks:0000:ResMgr.ResMgrImportHook',
                       'runtime.symbol:ResMgr.ResMgrImportHook',
                       'INSTANCE_OF'), pairs)

    def test_static_source_imports_and_inheritance_are_joined(self):
        from wotdata_store import WotDataStore
        static_root = os.path.join(self.root, 'StaticScripts')
        files_root = os.path.join(static_root, 'files')
        os.makedirs(files_root)
        records = {
            'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa': {
                'module_name': 'A', 'source_path': 'scripts/client/A.py',
                'source_type': 'loose_source', 'status': 'SOURCE_PARSED',
                'symbols': [{'qualified_name': 'Foo', 'name': 'Foo',
                             'kind': 'class', 'line': 1, 'bases': ['Base']}],
                'relationships': [
                    {'source_name': 'A', 'target_name': 'B',
                     'relation_type': 'IMPORTS', 'line_number': 1,
                     'evidence': 'Import statement'},
                    {'source_name': 'A.Foo', 'target_name': 'Base',
                     'relation_type': 'INHERITS', 'line_number': 2,
                     'evidence': 'Class base expression'}
                ],
                'calls': []
            },
            'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb': {
                'module_name': 'B', 'source_path': 'scripts/client/B.py',
                'source_type': 'loose_source', 'status': 'SOURCE_PARSED',
                'symbols': [{'qualified_name': 'Base', 'name': 'Base',
                             'kind': 'class', 'line': 1}],
                'relationships': [], 'calls': []
            }
        }
        for record_id, record in records.items():
            with open(os.path.join(files_root, record_id + '.json'), 'wb') as stream:
                stream.write(json.dumps(record).encode('utf-8'))
        state = {'complete': True, 'files': {
            'scripts/client/A.py': {'record_id': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa',
                'source_path': 'scripts/client/A.py', 'status': 'SOURCE_PARSED'},
            'scripts/client/B.py': {'record_id': 'bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb',
                'source_path': 'scripts/client/B.py', 'status': 'SOURCE_PARSED'}
        }}
        with open(os.path.join(static_root, 'scan_state.json'), 'wb') as stream:
            stream.write(json.dumps(state).encode('utf-8'))
        store = WotDataStore(self.root)
        index = store.finalize_research_graph()
        edges = list(store.research_graph.edges.values())
        active = [row for row in edges if row.get('status') != 'SUPERSEDED']
        pairs = set((row['source_id'], row['target_id'],
                     row['relation_type']) for row in active)
        self.assertIn(('root:static', 'static.source:scripts/client/A.py',
                       'CONTAINS'), pairs)
        self.assertIn(('static.source:scripts/client/A.py',
                       'static.source:scripts/client/B.py', 'IMPORTS'), pairs)
        self.assertIn(('static.symbol:scripts/client/A.py::Foo',
                       'static.symbol:scripts/client/B.py::Base',
                       'INHERITS'), pairs)
        self.assertEqual(index['static_ingestion']['sources'], 2)
        self.assertEqual(index['static_ingestion']['symbols'], 2)

    def test_layer_rebuild_keeps_previous_generation_on_publish_failure(self):
        first = self.graph.rebuild_layers()
        old_files = set()
        for layer in first['layers']:
            old_files.update(layer.get('files', []))
        self.assertTrue(old_files)
        index_path = os.path.join(self.graph.root, 'graph_index.json')
        with open(index_path, 'rb') as stream:
            old_index = stream.read()
        self.graph.add_node('unreachable:test', 'test', 'test', 'unit')
        original_write_json = self.graph._write_json
        def fail_index(path, value):
            if path.endswith('graph_index.json'):
                raise IOError('simulated layer index publish failure')
            return original_write_json(path, value)
        self.graph._write_json = fail_index
        self.assertRaises(IOError, self.graph.rebuild_layers)
        self.graph._write_json = original_write_json
        with open(index_path, 'rb') as stream:
            self.assertEqual(stream.read(), old_index)
        for name in old_files:
            self.assertTrue(os.path.isfile(os.path.join(self.graph.layer_root, name)))
        second = self.graph.rebuild_layers()
        new_files = set()
        for layer in second['layers']:
            new_files.update(layer.get('files', []))
        self.assertTrue(new_files)
        self.assertTrue(old_files.isdisjoint(new_files))
        for name in old_files:
            self.assertFalse(os.path.exists(os.path.join(self.graph.layer_root, name)))

    def test_new_shard_manifest_failure_rolls_back_registration(self):
        # ResearchGraph creates root nodes during initialization, so force a
        # deterministic shard rotation rather than assuming an empty graph.
        original_shards = list(self.graph.node_shards)
        self.assertTrue(original_shards)
        previous_name = original_shards[-1]
        previous_path = os.path.join(self.graph.root, previous_name)
        previous_size = os.path.getsize(previous_path)
        self.graph.shard_sizes[previous_name] = 16 * 1024 * 1024
        new_name = 'nodes.%04d.jsonl' % (len(original_shards) + 1)
        new_path = os.path.join(self.graph.root, new_name)

        original_write_json = self.graph._write_json
        def fail_manifest(path, value):
            if path.endswith('graph_store.json'):
                raise IOError('simulated manifest write failure')
            return original_write_json(path, value)
        self.graph._write_json = fail_manifest
        row = {'id': 'node:test', 'source_id': 'test'}
        self.assertRaises(IOError, self.graph._append, 'nodes', row)
        self.assertEqual(self.graph.node_shards, original_shards)
        self.assertFalse(os.path.exists(new_path))
        self.assertEqual(self.graph.shard_sizes[previous_name], 16 * 1024 * 1024)

        self.graph._write_json = original_write_json
        # Keep the simulated full-size marker so the retry also creates a
        # fresh shard and exercises successful manifest publication.
        self.graph._append('nodes', row)
        self.assertEqual(self.graph.node_shards, original_shards + [new_name])
        reloaded = ResearchGraph(self.root)
        self.assertIn('node:test', reloaded.nodes)

    def test_unproven_edge_rejected_and_reload(self):
        self.assertIsNone(self.graph.add_edge(
            'a', 'b', 'GUESSED', ''))
        self.graph.add_node('module:X', 'X', 'module', 'runtime')
        self.graph.add_edge('root:runtime', 'module:X', 'CONTAINS',
                            'loaded module inventory', source='REPL')
        graph2 = ResearchGraph(self.root)
        self.assertIn(graph2.node_id('module:X'), graph2.nodes)
        self.assertEqual(len(graph2.edges), len(self.graph.edges))


if __name__ == '__main__':
    unittest.main()
