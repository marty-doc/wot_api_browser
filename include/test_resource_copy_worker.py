# -*- coding: utf-8 -*-
from __future__ import print_function

import json
import os
import shutil
import tempfile
import unittest
import zipfile

from resource_copy_worker import copy_resource_candidate, copy_resource_type


class ResourceCopyWorkerTests(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.res_root = os.path.join(self.root, 'client', 'res')
        self.map_dir = os.path.join(self.root, 'maps')
        self.destination = os.path.join(self.root, 'project', 'res')
        os.makedirs(os.path.join(self.res_root, 'scripts'))
        os.makedirs(os.path.join(self.res_root, 'packages'))
        os.makedirs(self.map_dir)

        loose = os.path.join(self.res_root, 'scripts', 'Loose.def')
        stream = open(loose, 'wb')
        stream.write(b'loose-def')
        stream.close()

        package_path = os.path.join(self.res_root, 'packages', 'scripts.pkg')
        archive = zipfile.ZipFile(package_path, 'w', zipfile.ZIP_DEFLATED)
        try:
            archive.writestr('scripts/Packaged.def', b'packaged-def')
            archive.writestr('scripts/Ignore.xml', b'ignore')
        finally:
            archive.close()

        self.local_name = 'local.jsonl'
        self.virtual_name = 'virtual.jsonl'
        local = open(os.path.join(self.map_dir, self.local_name), 'wb')
        local.write((json.dumps({
            'path': 'scripts/Loose.def', 'source_type': 'local'
        }) + '\n').encode('utf-8'))
        local.write((json.dumps({
            'path': 'packages/scripts.pkg', 'source_type': 'local'
        }) + '\n').encode('utf-8'))
        local.close()

        virtual = open(os.path.join(self.map_dir, self.virtual_name), 'wb')
        virtual.write((json.dumps({
            'source_type': 'package',
            'package_path': 'packages/scripts.pkg',
            'member_path': 'scripts/Packaged.def'
        }) + '\n').encode('utf-8'))
        virtual.write((json.dumps({
            'source_type': 'package',
            'package_path': 'packages/scripts.pkg',
            'member_path': 'scripts/Ignore.xml'
        }) + '\n').encode('utf-8'))
        virtual.close()

        manifest = {
            'complete': True,
            'client_root': self.res_root,
            'local_maps': [self.local_name],
            'virtual_maps': [self.virtual_name]
        }
        self.manifest_path = os.path.join(
            self.map_dir, 'client_map_manifest.json')
        stream = open(self.manifest_path, 'wb')
        stream.write(json.dumps(manifest).encode('utf-8'))
        stream.close()

    def tearDown(self):
        shutil.rmtree(self.root)

    def test_copy_extension_from_loose_and_pkg(self):
        result = copy_resource_type(
            self.res_root, self.map_dir, self.manifest_path,
            '.def', self.destination)
        self.assertEqual(result['copied'], 2)
        self.assertEqual(result['errors'], 0)
        self.assertTrue(os.path.isfile(os.path.join(
            self.destination, 'scripts', 'Loose.def')))
        self.assertTrue(os.path.isfile(os.path.join(
            self.destination, 'scripts', 'Packaged.def')))
        self.assertFalse(os.path.exists(os.path.join(
            self.destination, 'scripts', 'Ignore.xml')))

    def test_existing_files_are_replaced(self):
        target = os.path.join(self.destination, 'scripts', 'Loose.def')
        os.makedirs(os.path.dirname(target))
        stream = open(target, 'wb')
        stream.write(b'old-project-copy')
        stream.close()
        result = copy_resource_type(
            self.res_root, self.map_dir, self.manifest_path,
            '.def', self.destination)
        self.assertEqual(result['replaced'], 1)
        self.assertEqual(result['skipped_existing'], 0)
        stream = open(target, 'rb')
        try:
            self.assertEqual(stream.read(), b'loose-def')
        finally:
            stream.close()

    def test_copy_one_mapped_resource_and_skip_identical_copy(self):
        loose_row = {
            'source_type': 'local',
            'virtual_path': 'scripts/Loose.def',
            'source_path': 'scripts/Loose.def'
        }
        first = copy_resource_candidate(
            self.res_root, loose_row, self.destination, max_bytes=1024)
        self.assertEqual(first['status'], 'copied')
        second = copy_resource_candidate(
            self.res_root, loose_row, self.destination, max_bytes=1024)
        self.assertEqual(second['status'], 'skipped_existing')
        package_row = {
            'source_type': 'package',
            'virtual_path': 'scripts/Packaged.def',
            'package_path': 'packages/scripts.pkg',
            'member_path': 'scripts/Packaged.def'
        }
        packaged = copy_resource_candidate(
            self.res_root, package_row, self.destination, max_bytes=1024)
        self.assertEqual(packaged['status'], 'copied')
        limited = copy_resource_candidate(
            self.res_root, loose_row, self.destination, max_bytes=2)
        self.assertEqual(limited['status'], 'skipped_size_limit')

    def test_copy_one_mapped_resource_never_overwrites_different_existing_file(self):
        target = os.path.join(self.destination, 'scripts', 'Loose.def')
        os.makedirs(os.path.dirname(target))
        stream = open(target, 'wb')
        stream.write(b'keep-original-project-file')
        stream.close()
        loose_row = {
            'source_type': 'local',
            'virtual_path': 'scripts/Loose.def',
            'source_path': 'scripts/Loose.def'
        }
        result = copy_resource_candidate(
            self.res_root, loose_row, self.destination, max_bytes=1024)
        self.assertEqual(result['status'], 'skipped_existing')
        stream = open(target, 'rb')
        try:
            self.assertEqual(stream.read(), b'keep-original-project-file')
        finally:
            stream.close()

    def test_package_member_uses_internal_path_without_package_folder(self):
        result = copy_resource_type(
            self.res_root, self.map_dir, self.manifest_path,
            '.def', self.destination)
        self.assertEqual(result['errors'], 0)
        self.assertTrue(os.path.isfile(os.path.join(
            self.destination, 'scripts', 'Packaged.def')))
        self.assertFalse(os.path.exists(os.path.join(
            self.destination, 'scripts.pkg')))
        self.assertFalse(os.path.exists(os.path.join(
            self.destination, 'packages')))


if __name__ == '__main__':
    unittest.main()
