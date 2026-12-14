# -*- coding: utf-8 -*-
from __future__ import print_function
import json
import os
import shutil
import tempfile
import unittest

from research_progress import ResearchProgress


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
        class QueueStub(object):
            def __init__(self):
                self.rows = []
            def put(self, row):
                self.rows.append(row)
        queue = QueueStub()
        progress = ResearchProgress(self.root, queue)
        progress.update('vfs.path:scripts', 'scripts', 'vfs_directory',
                        'vfs.directories', 'DISCOVERED', 1)
        self.assertEqual(queue.rows[0][0], 'research_node')
        self.assertEqual(queue.rows[0][1]['status'], 'DISCOVERED')
        self.assertTrue(os.path.isfile(progress.path))


if __name__ == '__main__':
    unittest.main()
