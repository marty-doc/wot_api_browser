# -*- coding: utf-8 -*-
from __future__ import print_function

import json
import os
import shutil
import struct
import sys
import tempfile
import zipfile

import client_map_worker
from client_map_worker import scan_client
from resource_pipeline import run_resource_pipeline, SUPPORTED_BINARY, SUPPORTED_TEXT
from packed_section_worker import encode_xml_bytes


class FakeStore(object):
    def __init__(self):
        self.records = []
        self.errors = []
        self.contracts = []

    def save_resource_artifact(self, topic, record, update_index=False):
        self.records.append((topic, record))
        return True

    def save_network_contract(self, source_path, analysis, source_artifact='', source_sha256=''):
        self.contracts.append((source_path, analysis, source_artifact, source_sha256))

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
        with open(os.path.join(loose, 'Vehicle.def'), 'wb') as stream:
            stream.write(b'<root><Properties/></root>')
        with open(os.path.join(loose, 'entities.xml'), 'wb') as stream:
            stream.write(b'<ClientServerEntities><Account><Parent>Entity</Parent></Account><Vehicle><Parent>Entity</Parent></Vehicle></ClientServerEntities>')
        packed = encode_xml_bytes(b'<root><node>value</node></root>')
        with open(os.path.join(loose, 'sample.model'), 'wb') as stream:
            stream.write(packed)
        with open(os.path.join(loose, 'sample.pyc'), 'wb') as stream:
            stream.write(b'NOPE' + b'\x00' * 24)
        with open(os.path.join(loose, 'sample.visual_processed'), 'wb') as stream:
            stream.write(packed)
        for extra_index in range(30):
            with open(os.path.join(loose, 'extra_%d.bin' % extra_index), 'wb') as stream:
                stream.write(b'opaque-resource-%d' % extra_index)
        mods_root = os.path.join(client, 'mods')
        res_mods_root = os.path.join(client, 'res_mods')
        os.makedirs(mods_root)
        os.makedirs(res_mods_root)
        with open(os.path.join(mods_root, 'ignored.xml'), 'wb') as stream:
            stream.write(b'<mod/>')
        with open(os.path.join(res_mods_root, 'ignored.xml'), 'wb') as stream:
            stream.write(b'<mod/>')
        dds_values = [124, 0, 1, 1, 0, 0, 0] + [0] * 11 + [32, 0, 0, 0, 0, 0, 0, 0] + [0] * 5
        with open(os.path.join(loose, 'sample.dds'), 'wb') as stream:
            stream.write(b'DDS ' + struct.pack('<31I', *dds_values) + struct.pack('B', 0))
        package_path = os.path.join(packages, 'sample.pkg')
        archive = zipfile.ZipFile(package_path, 'w', zipfile.ZIP_STORED)
        try:
            archive.writestr('gui/sample.gui', b'<gui><window/></gui>')
            archive.writestr('loose/sample.xml', b'<package-version/>')
            archive.writestr('mods/custom/ignored.gui', b'<mod/>')
            archive.writestr('res_mods/custom/ignored.gui', b'<mod/>')
        finally:
            archive.close()

        old_shard_bytes = client_map_worker.MAX_JSONL_SHARD_BYTES
        client_map_worker.MAX_JSONL_SHARD_BYTES = 500
        try:
            scan_client(client, maps)
        finally:
            client_map_worker.MAX_JSONL_SHARD_BYTES = old_shard_bytes
        with open(os.path.join(maps, 'client_map_manifest.json'), 'rb') as manifest_stream:
            map_manifest = json.loads(manifest_stream.read().decode('utf-8'))
        virtual_names = map_manifest.get('virtual_maps') or [map_manifest.get('virtual_map')]
        assert len(virtual_names) > 1, virtual_names
        for virtual_name in virtual_names:
            with open(os.path.join(maps, virtual_name), 'rb') as map_stream:
                map_rows = [json.loads(line.decode('utf-8')) for line in map_stream if line.strip()]
            assert not any((row.get('source_path') or '').startswith(('mods/', 'res_mods/'))
                           for row in map_rows)
            assert not any((row.get('member_path') or '').startswith(('mods/', 'res_mods/'))
                           for row in map_rows)
        assert '.model' in SUPPORTED_BINARY
        assert '.visual_processed' in SUPPORTED_BINARY
        assert '.primitives_processed' in SUPPORTED_BINARY
        assert '.pyc' not in SUPPORTED_BINARY
        assert '.py' not in SUPPORTED_TEXT
        store = FakeStore()
        unsafe_rejected = False
        try:
            run_resource_pipeline(
                client, maps, os.path.join(client, 'temp'), wotdata,
                include_dir, store, sys.executable)
        except ValueError:
            unsafe_rejected = True
        assert unsafe_rejected, 'Resource pipeline must reject TEMP inside the original client.'

        project_res = os.path.join(base, 'project_res')
        os.makedirs(project_res)
        result = run_resource_pipeline(
            client, maps, temp_root, wotdata, include_dir, store,
            sys.executable, project_res_root=project_res)
        assert result['status'] in ('complete', 'complete_with_warnings'), result
        assert result['processed'] == 7, result
        assert result['pending'] == 0, result
        assert os.path.isfile(os.path.join(project_res, 'res', 'loose', 'Vehicle.def'))
        assert os.path.isfile(os.path.join(project_res, 'res', 'loose', 'entities.xml'))
        catalog_path = os.path.join(wotdata, 'Models', 'catalog.json')
        assert os.path.isfile(catalog_path), catalog_path
        with open(catalog_path, 'rb') as catalog_stream:
            catalog = json.loads(catalog_stream.read().decode('utf-8'))
        assert catalog['model_count'] == 1, catalog
        assert '.visual_processed' in [item['extension'] for item in catalog['models'][0]['resources']]
        assert len(store.records) == 7, store.records
        assert len(store.contracts) == 2, store.contracts
        sample_record = [record for topic, record in store.records
                         if record.get('path') == 'res/loose/sample.xml'][0]
        assert sample_record.get('source_variant_conflict') is True, sample_record
        assert len(sample_record.get('source_aliases', [])) == 1, sample_record
        contract_paths = [row[0] for row in store.contracts]
        assert any(path.endswith('Vehicle.def') for path in contract_paths), contract_paths
        assert any(path.endswith('entities.xml') for path in contract_paths), contract_paths
        priority_paths = [record['path'] for topic, record in store.records[:2]]
        assert any(path.endswith('Vehicle.def') for path in priority_paths), priority_paths
        assert any(path.endswith('entities.xml') for path in priority_paths), priority_paths
        assert not any(record['extension'] in ('.py', '.pyc')
                       for topic, record in store.records)
        for topic, record in store.records:
            assert record['status'] in ('inspected', 'decoded', 'decoded_xml_fallback', 'needs_review')
            artifact = os.path.join(wotdata, *record['artifact_path'].split('/'))
            assert os.path.isfile(artifact)
            assert os.path.getsize(artifact) > 0
        assert os.path.isfile(os.path.join(client, 'res', 'loose', 'sample.xml'))
        with open(os.path.join(client, 'res', 'loose', 'sample.pyc'), 'rb') as original_stream:
            assert original_stream.read() == b'NOPE' + b'\x00' * 24
        assert os.path.isfile(package_path)
        work_root = os.path.join(temp_root, 'resource_work')
        assert not os.path.exists(os.path.join(work_root, 'local',
                                               'res', 'loose', 'sample.xml'))
        assert not os.path.exists(os.path.join(work_root, 'local',
                                               'res', 'loose', 'sample.pyc'))
        assert not store.errors
        print('PASS: all supported non-Python resources processed; Python stays in filtered static analysis; client originals unchanged.')
    finally:
        shutil.rmtree(base)


if __name__ == '__main__':
    main()
