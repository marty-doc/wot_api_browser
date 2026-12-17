# -*- coding: utf-8 -*-
from __future__ import print_function

import json
import os
import shutil
import tempfile
import threading
import zipfile

import client_res_browser as client_map_worker

from client_res_browser import (
    scan_client, copy_local_resource, copy_package_resource,
    remove_temp_copy, build_file_type_catalog, build_resource_tree
)


def main():
    client_map_worker.MAX_JSONL_SHARD_BYTES = 500
    base = tempfile.mkdtemp(prefix='wot_client_map_test_')
    root = os.path.join(base, 'client')
    os.makedirs(root)
    try:
        res_root = os.path.join(root, 'res')
        package_dir = os.path.join(res_root, 'packages')
        loose_dir = os.path.join(res_root, 'loose')
        empty_dir = os.path.join(res_root, 'empty_folder')
        os.makedirs(package_dir)
        os.makedirs(loose_dir)
        os.makedirs(empty_dir)
        loose_path = os.path.join(loose_dir, 'loose.xml')
        stream = open(loose_path, 'wb')
        stream.write(b'<root/>')
        stream.close()
        ignored_mod = os.path.join(loose_dir, 'ignored.wotmod')
        mod_stream = open(ignored_mod, 'wb')
        mod_stream.write(b'not-scanned')
        mod_stream.close()
        dotfile_path = os.path.join(loose_dir, '.stylelintignore')
        dotfile_stream = open(dotfile_path, 'wb')
        dotfile_stream.write(b'node_modules')
        dotfile_stream.close()
        dotjson_path = os.path.join(loose_dir, '.config.json')
        dotjson_stream = open(dotjson_path, 'wb')
        dotjson_stream.write(b'{ }')
        dotjson_stream.close()
        for extra_index in range(30):
            extra_path = os.path.join(loose_dir, 'extra_%d.bin' % extra_index)
            extra_stream = open(extra_path, 'wb')
            extra_stream.write(b'opaque-resource-%d' % extra_index)
            extra_stream.close()

        pkg_path = os.path.join(package_dir, 'scripts.pkg')
        archive = zipfile.ZipFile(pkg_path, 'w', zipfile.ZIP_STORED)
        try:
            archive.writestr('scripts/client/example.pyc', b'compiled')
            archive.writestr('scripts/client/config.xml', b'<root/>')
        finally:
            archive.close()

        output = os.path.join(base, 'browser_wotdata', '_system', 'client_maps')
        original_shard_limit = client_map_worker.MAX_JSONL_SHARD_BYTES
        client_map_worker.MAX_JSONL_SHARD_BYTES = 2048
        manifest = scan_client(res_root, output)
        client_map_worker.MAX_JSONL_SHARD_BYTES = original_shard_limit
        assert manifest['local_file_count'] >= 2
        assert manifest['package_count'] == 1
        assert manifest['virtual_candidate_count'] == 34
        assert manifest['complete'] is True
        catalog_dir = os.path.join(base, 'browser_wotdata', 'FileTypes')
        local_map_paths = [os.path.join(output, name)
                           for name in manifest.get('local_maps', [manifest['local_map']])]
        virtual_map_paths = [os.path.join(output, name)
                             for name in manifest.get('virtual_maps', [manifest['virtual_map']])]
        assert len(manifest.get('local_maps', [])) > 1
        for shard_name in manifest.get('local_maps', []) + manifest.get('virtual_maps', []):
            assert os.path.getsize(os.path.join(output, shard_name)) <= manifest.get('jsonl_shard_limit_bytes', client_map_worker.MAX_JSONL_SHARD_BYTES)
        catalog = build_file_type_catalog(local_map_paths, virtual_map_paths, catalog_dir)
        tree_path = os.path.join(output, 'resource_tree.json')
        tree = build_resource_tree(local_map_paths, virtual_map_paths, tree_path, res_root)
        assert tree['logical_file_count'] >= 3
        assert os.path.isfile(tree_path)
        tree_payload = json.load(open(tree_path, 'rb'))
        assert tree_payload['root']['name'] == 'res'
        tree_text = open(tree_path, 'rb').read()
        assert b'scripts' in tree_text and b'loose' in tree_text
        assert b'empty_folder' in tree_text
        assert b'ignored.wotmod' not in tree_text
        assert catalog['local_file_count'] == manifest['local_file_count']
        assert catalog['package_member_count'] == 2
        assert catalog['total_file_occurrences'] == catalog['local_file_count'] + 2
        with open(os.path.join(catalog_dir, 'catalog.json'), 'rb') as catalog_stream:
            saved_catalog = json.loads(catalog_stream.read().decode('utf-8'))
        assert saved_catalog['extension_count'] >= 3
        extension_names = [row['extension'] for row in saved_catalog['extensions']]
        assert '.stylelintignore' in extension_names
        assert '[no extension]' not in extension_names
        assert '.pkg' not in [row['extension'] for row in saved_catalog['extensions']]
        with open(os.path.join(catalog_dir, 'catalog.md'), 'rb') as catalog_stream:
            catalog_markdown = catalog_stream.read()
            assert b'PKG members' in catalog_markdown
            assert b'`.pkg`' not in catalog_markdown
        for map_name in (manifest.get('local_maps', [manifest['local_map']]) +
                         manifest.get('virtual_maps', [manifest['virtual_map']])):
            map_path = os.path.join(output, map_name)
            with open(map_path, 'rb') as map_stream:
                rows = [json.loads(line.decode('utf-8'))
                        for line in map_stream if line.strip()]
            assert rows

        local_copy = copy_local_resource(res_root, 'loose/loose.xml',
                                         os.path.join(base, 'browser_temp'))
        assert os.path.isfile(local_copy)
        assert open(local_copy, 'rb').read() == b'<root/>'

        package_copy = copy_package_resource(res_root, 'packages/scripts.pkg',
            'scripts/client/config.xml', os.path.join(base, 'browser_temp'))
        assert open(package_copy, 'rb').read() == b'<root/>'
        assert os.path.isfile(pkg_path)
        assert os.path.isfile(loose_path)

        remove_temp_copy(os.path.join(base, 'browser_temp'), package_copy)
        assert not os.path.exists(package_copy)
        try:
            remove_temp_copy(os.path.join(base, 'browser_temp'), pkg_path)
            raise AssertionError('Deletion outside TEMP was not blocked.')
        except ValueError:
            pass

        second_pkg = os.path.join(package_dir, 'vehicles.pkg')
        archive = zipfile.ZipFile(second_pkg, 'w', zipfile.ZIP_STORED)
        try:
            archive.writestr('vehicles/test/second.pyc', b'compiled-two')
            archive.writestr('scripts/client/another.xml', b'<another/>')
        finally:
            archive.close()

        stop_event = threading.Event()
        def stop_after_first_package(done, total, current, error):
            if done == 1:
                stop_event.set()
        partial_manifest = scan_client(res_root, output,
            progress_callback=stop_after_first_package, stop_event=stop_event)
        assert partial_manifest['complete'] is False
        previous_manifest = json.load(open(os.path.join(output, 'client_map_manifest.json'), 'rb'))
        assert previous_manifest['complete'] is True
        marker_path = os.path.join(output, 'client_map_incomplete.json')
        assert os.path.isfile(marker_path)
        marker = json.load(open(marker_path, 'rb'))
        assert os.path.isfile(os.path.join(output, marker['local_building']))
        assert os.path.isfile(os.path.join(output, marker['virtual_building']))

        stop_event.clear()
        resumed_manifest = scan_client(res_root, output, stop_event=stop_event, resume=True)
        assert resumed_manifest['complete'] is True
        assert resumed_manifest['package_count'] == 2
        assert resumed_manifest['virtual_candidate_count'] == manifest['virtual_candidate_count'] + 2
        assert not os.path.exists(marker_path)
        resumed_local_paths = [os.path.join(output, name)
                               for name in resumed_manifest.get('local_maps', [resumed_manifest['local_map']])]
        resumed_virtual_paths = [os.path.join(output, name)
                                 for name in resumed_manifest.get('virtual_maps', [resumed_manifest['virtual_map']])]
        resumed_tree = build_resource_tree(
            resumed_local_paths, resumed_virtual_paths,
            os.path.join(output, 'resource_tree_resumed.json'), res_root)

        def find_child(node, name):
            for child in node.get('children', []):
                if child.get('name', '').lower() == name.lower():
                    return child
            return None

        resumed_payload = json.load(open(
            os.path.join(output, 'resource_tree_resumed.json'), 'rb'))
        scripts_node = find_child(resumed_payload['root'], 'scripts')
        client_node = find_child(scripts_node, 'client') if scripts_node else None
        assert client_node is not None
        assert find_child(client_node, 'config.xml') is not None
        assert find_child(client_node, 'another.xml') is not None

        print('PASS: res map, merged PKG folders, empty directories, extension catalog, TEMP safety and resumable scan.')
    finally:
        shutil.rmtree(base)


if __name__ == '__main__':
    main()
