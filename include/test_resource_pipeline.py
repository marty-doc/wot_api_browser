# -*- coding: utf-8 -*-
from __future__ import print_function

import json
import os
import shutil
import struct
import sys
import tempfile
import zipfile

from client_map_worker import scan_client
from resource_pipeline import run_resource_pipeline, SUPPORTED_BINARY
from packed_section_worker import encode_xml_bytes


class FakeStore(object):
    def __init__(self):
        self.records = []
        self.errors = []

    def save_resource_artifact(self, topic, record, update_index=False):
        self.records.append((topic, record))
        return True

    def save_error_record(self, category, target, error):
        self.errors.append((category, target, error))

    def flush_index(self):
        return True


def main():
    base = tempfile.mkdtemp(prefix='wot_resource_pipeline_test_')
    client = os.path.join(base, 'client')
    temp_root = os.path.join(base, 'temp')
    wotdata = os.path.join(base, 'wotdata')
    maps = os.path.join(wotdata, '_system', 'client_maps')
    include_dir = os.path.dirname(os.path.abspath(__file__))
    try:
        loose = os.path.join(client, 'res', 'loose')
        packages = os.path.join(client, 'res', 'packages')
        os.makedirs(loose)
        os.makedirs(packages)
        with open(os.path.join(loose, 'sample.xml'), 'wb') as stream:
            stream.write(b'<root><child value="1"/></root>')
        packed = encode_xml_bytes(b'<root><node>value</node></root>')
        with open(os.path.join(loose, 'sample.model'), 'wb') as stream:
            stream.write(packed)
        with open(os.path.join(loose, 'sample.pyc'), 'wb') as stream:
            stream.write(b'NOPE' + b'\x00' * 24)
        with open(os.path.join(loose, 'sample.visual_processed'), 'wb') as stream:
            stream.write(packed)
        dds_values = [124, 0, 1, 1, 0, 0, 0] + [0] * 11 + [32, 0, 0, 0, 0, 0, 0, 0] + [0] * 5
        with open(os.path.join(loose, 'sample.dds'), 'wb') as stream:
            stream.write(b'DDS ' + struct.pack('<31I', *dds_values) + struct.pack('B', 0))
        package_path = os.path.join(packages, 'sample.pkg')
        archive = zipfile.ZipFile(package_path, 'w', zipfile.ZIP_STORED)
        try:
            archive.writestr('gui/sample.gui', b'<gui><window/></gui>')
        finally:
            archive.close()

        scan_client(client, maps)
        assert '.model' not in SUPPORTED_BINARY
        assert '.visual_processed' not in SUPPORTED_BINARY
        assert '.primitives_processed' not in SUPPORTED_BINARY
        store = FakeStore()
        unsafe_rejected = False
        try:
            run_resource_pipeline(
                client, maps, os.path.join(client, 'temp'), wotdata,
                include_dir, store, sys.executable)
        except ValueError:
            unsafe_rejected = True
        assert unsafe_rejected, 'Resource pipeline must reject TEMP inside the original client.'

        result = run_resource_pipeline(
            client, maps, temp_root, wotdata, include_dir, store,
            sys.executable)
        assert result['status'] == 'pending', result
        assert result['processed'] == 4, result
        assert result['pending'] == 1, result
        catalog_path = os.path.join(wotdata, 'Models', 'catalog.json')
        assert os.path.isfile(catalog_path), catalog_path
        with open(catalog_path, 'rb') as catalog_stream:
            catalog = json.loads(catalog_stream.read().decode('utf-8'))
        assert catalog['model_count'] == 1, catalog
        assert '.visual_processed' in [item['extension'] for item in catalog['models'][0]['resources']]
        assert len(store.records) == 4, store.records
        retained_pyc = False
        for topic, record in store.records:
            if record['extension'] == '.pyc':
                assert record['status'] == 'needs_decompiler', record
                assert record['details'].get('temp_copy_retained_for_retry') is True
                retained_pyc = True
                continue
            assert record['status'] in ('inspected', 'decoded', 'decoded_xml_fallback')
            artifact = os.path.join(wotdata, *record['artifact_path'].split('/'))
            assert os.path.isfile(artifact)
            assert os.path.getsize(artifact) > 0
        assert retained_pyc
        assert os.path.isfile(os.path.join(client, 'res', 'loose', 'sample.xml'))
        with open(os.path.join(client, 'res', 'loose', 'sample.pyc'), 'rb') as original_stream:
            assert original_stream.read() == b'NOPE' + b'\x00' * 24
        assert os.path.isfile(package_path)
        work_root = os.path.join(temp_root, 'resource_work')
        assert not os.path.exists(os.path.join(work_root, 'local',
                                               'res', 'loose', 'sample.xml'))
        assert os.path.isfile(os.path.join(work_root, 'local',
                                           'res', 'loose', 'sample.pyc'))
        assert not store.errors
        print('PASS: client originals unchanged; successful TEMP cleanup; unsupported .pyc retained for retry.')
    finally:
        shutil.rmtree(base)


if __name__ == '__main__':
    main()
