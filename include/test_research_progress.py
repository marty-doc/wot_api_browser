# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import tempfile
import unittest

from research_progress import ResearchProgress


class QueueStub(object):
    def __init__(self):
        self.rows = []
    def put(self, row):
        self.rows.append(row)


class ResearchProgressTests(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix='wot_progress_')

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def test_journal_keeps_latest_status_and_hierarchy_fields(self):
        progress = ResearchProgress(self.root)
        progress.update('runtime.module:BigWorld', 'BigWorld',
                        'runtime_module', 'runtime.modules',
                        'DISCOVERED', 2, {'path': '<built-in>'})
        progress.update('runtime.module:BigWorld', 'BigWorld',
                        'runtime_module', 'runtime.modules',
                        'INSPECTING', 2)
        progress.update('runtime.module:BigWorld', 'BigWorld',
                        'runtime_module', 'runtime.modules',
                        'INSPECTED', 2, {'objects': 12})
        rows = progress.read_events()
        self.assertEqual(len(rows), 3)
        self.assertEqual(rows[-1]['status'], 'INSPECTED')
        self.assertEqual(rows[-1]['parent_id'], 'runtime.modules')
        self.assertEqual(rows[-1]['details']['objects'], 12)

    def test_events_are_sent_to_ui_queue(self):
        queue = QueueStub()
        progress = ResearchProgress(self.root, queue)
        progress.update('vfs.path:scripts', 'scripts', 'vfs_directory',
                        'vfs.directories', 'DISCOVERED', 1)
        node_events = [row for row in queue.rows if row[0] == 'research_node']
        self.assertTrue(node_events)
        self.assertEqual(node_events[0][1]['status'], 'DISCOVERED')
        self.assertTrue(os.path.isfile(progress.path))

    def test_layer_ledger_tracks_frontier_and_live_status(self):
        queue = QueueStub()
        progress = ResearchProgress(self.root, queue)
        self.assertIsNotNone(progress.layers)
        progress.update('runtime.module:A', 'A', 'module',
                        'runtime.modules', 'INSPECTED', 1)
        progress.update('runtime.module:B', 'B', 'module',
                        'runtime.modules', 'DISCOVERED', 1)
        progress.update('runtime.symbol:A.run', 'run', 'function',
                        'runtime.module:A', 'DISCOVERED', 2)
        snapshot = progress.flush_layers()
        runtime = [row for row in snapshot['scopes']
                   if row['scope'] == 'runtime'][0]
        levels = dict((row['level'], row) for row in runtime['levels'])
        self.assertEqual(levels[1]['node_count'], 2)
        self.assertEqual(levels[1]['pending_count'], 1)
        self.assertEqual(runtime['next_open_level'], 1)
        self.assertFalse(runtime['advance_allowed'])
        self.assertTrue(any(row[0] == 'research_layers'
                            for row in queue.rows))

        progress.update('runtime.module:B', 'B', 'module',
                        'runtime.modules', 'INSPECTED', 1)
        progress.update('runtime.symbol:A.run', 'run', 'function',
                        'runtime.module:A', 'INSPECTED', 2)
        snapshot = progress.flush_layers()
        runtime = [row for row in snapshot['scopes']
                   if row['scope'] == 'runtime'][0]
        self.assertIsNone(runtime['next_open_level'])
        self.assertTrue(runtime['advance_allowed'])

    def test_dispatcher_blocks_deeper_layer_until_all_peers_settle(self):
        progress = ResearchProgress(self.root)
        ledger = progress.layers
        ledger.record_dispatch('vfs', 1, 'vfs.path:a', 'DISCOVERED')
        ledger.record_dispatch('vfs', 1, 'vfs.path:b', 'INSPECTED')
        self.assertFalse(ledger.can_start('vfs', 2))
        ledger.record_dispatch('vfs', 1, 'vfs.path:a', 'INSPECTED')
        self.assertTrue(ledger.can_start('vfs', 2))

    def test_contract_layer_blocks_resource_layers(self):
        progress = ResearchProgress(self.root)
        ledger = progress.layers
        ledger.record_dispatch('contracts', 0, 'resource.item:entities.xml',
                               'INSPECTING')
        self.assertFalse(ledger.can_start('resources', 1))
        ledger.record_dispatch('contracts', 0, 'resource.item:entities.xml',
                               'INSPECTED')
        self.assertTrue(ledger.can_start('resources', 1))

    def test_snapshot_preserves_dispatch_scopes(self):
        progress = ResearchProgress(self.root)
        ledger = progress.layers
        ledger.record_dispatch('contracts', 0, 'resource.item:entities.xml',
                               'INSPECTED')
        ledger.record_dispatch('resources', 1, 'resource.item:vehicles/a.model',
                               'DISCOVERED')
        snapshot = ledger.snapshot(force=True)
        scopes = set(row['scope'] for row in snapshot['scopes'])
        self.assertIn('contracts', scopes)
        self.assertIn('resources', scopes)

    def test_scope_state_reports_open_tasks(self):
        progress = ResearchProgress(self.root)
        ledger = progress.layers
        ledger.record_dispatch('runtime', 2, 'runtime.module:Alpha',
                               'INSPECTING')
        self.assertEqual(ledger.scope_state('runtime')['pending'], 1)
        ledger.record_dispatch('runtime', 2, 'runtime.module:Alpha',
                               'INSPECTED')
        self.assertEqual(ledger.scope_state('runtime')['pending'], 0)

    def test_dispatch_errors_are_terminal_coverage_gaps(self):
        progress = ResearchProgress(self.root)
        ledger = progress.layers
        ledger.record_dispatch('static_scripts', 1, 'static.source:a.py',
                               'ERROR')
        self.assertTrue(ledger.can_start('static_scripts', 2))

    def test_layer_snapshots_are_batched_for_large_scans(self):
        progress = ResearchProgress(self.root)
        ledger = progress.layers
        writes = []
        ledger._write = lambda payload: writes.append(payload)
        for index in range(249):
            ledger.record({
                'node_id': 'runtime.module:%d' % index,
                'scope': 'runtime', 'level': 1, 'status': 'DISCOVERED'
            })
        self.assertEqual(len(writes), 0)
        ledger.record({
            'node_id': 'runtime.module:249',
            'scope': 'runtime', 'level': 1, 'status': 'DISCOVERED'
        })
        self.assertEqual(len(writes), 1)

    def test_layer_ledger_recovers_from_append_only_journal(self):
        progress = ResearchProgress(self.root)
        progress.update('static.source:a.py', 'a.py', 'source',
                        'static.sources', 'INSPECTING', 1)
        progress.update('static.source:a.py', 'a.py', 'source',
                        'static.sources', 'INSPECTED', 1)
        recovered = ResearchProgress(self.root)
        snapshot = recovered.flush_layers()
        static = [row for row in snapshot['scopes']
                  if row['scope'] == 'static'][0]
        self.assertEqual(static['levels'][0]['level'], 1)
        self.assertEqual(static['levels'][0]['settled_count'], 1)
        self.assertEqual(static['levels'][0]['state'], 'COMPLETE')


if __name__ == '__main__':
    unittest.main()
