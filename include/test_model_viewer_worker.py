# -*- coding: utf-8 -*-
from __future__ import print_function

import os
import tempfile
import unittest

import model_viewer_worker


class ModelViewerWorkerTests(unittest.TestCase):

    def test_core_worker_registry(self):
        self.assertIn('.model', model_viewer_worker.CORE_WORKERS)
        self.assertIn('.visual_processed', model_viewer_worker.CORE_WORKERS)
        self.assertIn('.primitives_processed', model_viewer_worker.CORE_WORKERS)
        self.assertIn('.dds', model_viewer_worker.CORE_WORKERS)

    def test_safe_relative_normalizes_separators(self):
        self.assertEqual(
            model_viewer_worker._safe_relative(r'vehicles\russian\test.model'),
            'vehicles/russian/test.model')

    def test_safe_relative_rejects_parent_escape(self):
        self.assertRaises(ValueError,
            model_viewer_worker._safe_relative, '../outside.model')

    def test_safe_relative_rejects_drive_path(self):
        self.assertRaises(ValueError,
            model_viewer_worker._safe_relative, 'C:/outside.model')

    def test_analysis_workspace_accepts_temp_child(self):
        root = os.path.abspath(os.path.join(os.getcwd(), 'model-viewer-temp'))
        child = os.path.join(root, 'model_viewer', 'analysis')
        self.assertEqual(
            model_viewer_worker._analysis_workspace(root, child),
            os.path.realpath(child))

    def test_analysis_workspace_rejects_wotdata_outside_temp(self):
        root = os.path.abspath(os.path.join(os.getcwd(), 'model-viewer-temp'))
        outside = os.path.abspath(os.path.join(os.getcwd(), 'wotdata', 'Models', 'analysis'))
        self.assertRaises(ValueError,
            model_viewer_worker._analysis_workspace, root, outside)

    def test_analysis_workspace_rejects_temp_root_itself(self):
        root = os.path.abspath(os.path.join(os.getcwd(), 'model-viewer-temp'))
        self.assertRaises(ValueError,
            model_viewer_worker._analysis_workspace, root, root)

    def test_model_source_is_copied_through_project_res_before_temp(self):
        root = tempfile.mkdtemp()
        source_root = os.path.join(root, 'client', 'res')
        project_root = os.path.join(root, 'browser', 'res')
        temp_root = os.path.join(root, 'browser', 'TEMP')
        os.makedirs(os.path.join(source_root, 'vehicles'))
        source_path = os.path.join(source_root, 'vehicles', 'sample.model')
        stream = open(source_path, 'wb')
        stream.write(b'model-payload')
        stream.close()
        resource = {
            'path': 'vehicles/sample.model',
            'source_type': 'loose',
            'package_path': '',
            'member_path': ''
        }
        temp_path = model_viewer_worker._source_temp(
            resource, source_root, temp_root, project_root)
        project_copy = os.path.join(project_root, 'vehicles', 'sample.model')
        self.assertTrue(os.path.isfile(project_copy))
        self.assertTrue(os.path.isfile(temp_path))
        self.assertEqual(open(project_copy, 'rb').read(), b'model-payload')
        self.assertEqual(open(temp_path, 'rb').read(), b'model-payload')

    def test_inside_rejects_parent_path(self):
        root = os.path.abspath(os.path.join(os.getcwd(), 'model-viewer-test-root'))
        child = os.path.join(root, 'inside.bin')
        outside = root + '_outside' + os.sep + 'outside.bin'
        self.assertTrue(model_viewer_worker._inside(root, child))
        self.assertFalse(model_viewer_worker._inside(root, outside))


if __name__ == '__main__':
    unittest.main()
