# -*- coding: utf-8 -*-
from __future__ import print_function

import json
import os
import shutil
import tempfile

from model_catalog_worker import build_model_catalog


def _write_jsonl(path, rows):
    stream = open(path, 'wb')
    try:
        for row in rows:
            stream.write(json.dumps(row).encode('utf-8') + b'\n')
    finally:
        stream.close()


def main():
    root = tempfile.mkdtemp(prefix='wot_model_catalog_test_')
    maps = os.path.join(root, 'maps')
    data = os.path.join(root, 'wotdata')
    os.makedirs(maps)
    try:
        rows = [
            {'virtual_path': 'vehicles/usa/T1/test.model',
             'source_type': 'loose', 'size_bytes': 100},
            {'virtual_path': 'vehicles/usa/T1/test.visual_processed',
             'source_type': 'package', 'package_path': 'res/packages/a.pkg',
             'member_path': 'vehicles/usa/T1/test.visual_processed',
             'size_bytes': 200},
            {'virtual_path': 'vehicles/usa/T1/test.primitives_processed',
             'source_type': 'package', 'package_path': 'res/packages/a.pkg',
             'member_path': 'vehicles/usa/T1/test.primitives_processed',
             'size_bytes': 300},
            {'virtual_path': 'vehicles/usa/T1/tank.dds',
             'source_type': 'loose', 'size_bytes': 400},
            {'virtual_path': 'vehicles/usa/T1/collision.havok',
             'source_type': 'loose', 'size_bytes': 500},
            {'virtual_path': 'vehicles/usa/T2/other.model',
             'source_type': 'loose', 'size_bytes': 600}
        ]
        _write_jsonl(os.path.join(maps, 'virtual.jsonl'), rows)
        manifest = {'complete': True, 'virtual_map': 'virtual.jsonl',
                    'client_root': 'C:/WoT', 'created_utc': 'test'}
        stream = open(os.path.join(maps, 'client_map_manifest.json'), 'wb')
        try:
            stream.write(json.dumps(manifest).encode('utf-8'))
        finally:
            stream.close()
        catalog = build_model_catalog(maps, data)
        assert catalog['model_count'] == 2, catalog
        first = catalog['models'][0]
        assert first['nation'] == 'usa'
        assert first['vehicle'] == 'T1'
        paths = [item['path'] for item in first['resources']]
        assert 'vehicles/usa/T1/test.visual_processed' in paths
        assert 'vehicles/usa/T1/test.primitives_processed' in paths
        assert 'vehicles/usa/T1/tank.dds' in paths
        assert 'vehicles/usa/T1/collision.havok' in paths
        assert os.path.isfile(os.path.join(data, 'Models', 'catalog.json'))
        assert os.path.isfile(os.path.join(data, 'Models', 'catalog.md'))
        print('PASS: metadata-only model catalog, same-basename links and same-directory candidates.')
    finally:
        shutil.rmtree(root)


if __name__ == '__main__':
    main()
