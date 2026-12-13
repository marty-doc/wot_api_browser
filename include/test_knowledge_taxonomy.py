# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import tempfile
import unittest

from knowledge_taxonomy import KnowledgeTaxonomy, classify_module, classify_resource


class KnowledgeTaxonomyTests(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='wot_taxonomy_test_')

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def test_tree_and_classification(self):
        store = KnowledgeTaxonomy(self.root)
        self.assertTrue(os.path.isfile(os.path.join(self.root, '_index', 'tree.json')))
        self.assertEqual(classify_module('BigWorld'),
                         ('01_cpp_core', '01_bigworld'))
        self.assertEqual(classify_module('Physics'),
                         ('01_cpp_core', '05_physics_world'))
        self.assertEqual(classify_module('gui.shared.g_itemsCache')[0],
                         '03_python_scripts')
        self.assertEqual(classify_resource('scripts/entity_defs/Vehicle.def')[0],
                         '04_network_contracts')
        self.assertEqual(classify_resource('scripts/client/Account.py')[0],
                         '03_python_scripts')
        self.assertEqual(classify_resource('scripts.pkg')[0],
                         '02_vfs_inventory')
        self.assertEqual(classify_resource('vehicles/germany/G00_Lada/undamaged.model'),
                         ('05_data_resources', '05_models_geometry'))
        self.assertTrue(os.path.isdir(os.path.join(
            self.root, '02_vfs_inventory', '01_vfs_namespace')))
        self.assertTrue(os.path.isfile(os.path.join(
            self.root, '01_cpp_core', '01_bigworld', 'topic.json')))
        self.assertTrue(store.register_static_manifest({
            'complete': True,
            'counts': {'candidates': 20, 'analyzed_this_run': 18,
                       'unchanged_or_skipped': 2, 'deduplicated_sources': 1,
                       'errors': 0}}))
        self.assertTrue(os.path.isfile(os.path.join(
            self.root, '03_python_scripts', '02_packages_modules', 'topic.json')))

    def test_static_source_index_is_grouped_and_deduplicated(self):
        store = KnowledgeTaxonomy(self.root)
        static_root = os.path.join(self.root, 'StaticScripts')
        os.makedirs(static_root)
        record_id = 'a' * 40
        state = {
            'files': {
                'loose||scripts/client/gui/shared/Panel.py': {
                    'record_id': record_id, 'source_path': 'scripts/client/gui/shared/Panel.py',
                    'source_type': 'loose', 'package_path': '', 'sha1': 'b' * 40,
                    'status': 'SOURCE_PARSED'
                },
                'package|scripts.pkg|scripts/client/gui/shared/Panel.py': {
                    'record_id': record_id, 'source_path': 'scripts/client/gui/shared/Panel.py',
                    'source_type': 'package', 'package_path': 'scripts.pkg', 'sha1': 'b' * 40,
                    'status': 'DUPLICATE_CONTENT'
                }
            }
        }
        with open(os.path.join(static_root, 'scan_state.json'), 'wb') as stream:
            stream.write(json.dumps(state).encode('utf-8'))
        self.assertTrue(store.register_static_manifest({
            'complete': True, 'counts': {'candidates': 2, 'deduplicated_sources': 1}
        }))
        self.assertFalse(store.register_static_manifest({
            'complete': True, 'counts': {'candidates': 2, 'deduplicated_sources': 1}
        }))
        topic = os.path.join(self.root, '03_python_scripts', '04_gui')
        with open(os.path.join(topic, 'records.0001.jsonl'), 'rb') as stream:
            rows = [json.loads(line.decode('utf-8')) for line in stream]
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]['record_id'], record_id)
        self.assertEqual(len(rows[0]['aliases']), 2)
        self.assertEqual(rows[0]['artifact'],
                         'StaticScripts/files/' + record_id + '.json')

    def test_dedup_and_revision(self):
        store = KnowledgeTaxonomy(self.root)
        row = {'id': 'module:test', 'kind': 'module', 'name': 'BigWorld',
               'artifact': 'BigWorld/BigWorld.json'}
        self.assertTrue(store.register('01_cpp_core', '01_bigworld', row))
        self.assertFalse(store.register('01_cpp_core', '01_bigworld', row))
        changed = dict(row)
        changed['status'] = 'inspected'
        self.assertTrue(store.register('01_cpp_core', '01_bigworld', changed))
        meta_path = os.path.join(self.root, '01_cpp_core', '01_bigworld', 'topic.json')
        with open(meta_path, 'rb') as stream:
            meta = json.loads(stream.read().decode('utf-8'))
        self.assertEqual(meta['record_count'], 2)

    def test_jsonl_shard_rotation(self):
        store = KnowledgeTaxonomy(self.root, max_file_bytes=4096)
        for index in range(40):
            store.register('11_unknowns_coverage', '06_hypotheses', {
                'id': 'row-%d' % index, 'detail': 'x' * 350, 'target': str(index)})
        folder = os.path.join(self.root, '11_unknowns_coverage', '06_hypotheses')
        with open(os.path.join(folder, 'topic.json'), 'rb') as stream:
            meta = json.loads(stream.read().decode('utf-8'))
        self.assertGreater(len(meta['jsonl_shards']), 1)
        for name in meta['jsonl_shards']:
            self.assertLessEqual(os.path.getsize(os.path.join(folder, name)), 4096)


if __name__ == '__main__':
    unittest.main()
