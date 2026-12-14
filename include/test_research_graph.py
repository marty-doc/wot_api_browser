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
