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
        self.assertEqual(queue.rows[0][0], 'research_node')
        self.assertEqual(queue.rows[0][1]['status'], 'DISCOVERED')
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
