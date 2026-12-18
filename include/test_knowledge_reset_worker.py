# -*- coding: utf-8 -*-
from __future__ import print_function
import os
import shutil
import tempfile

from knowledge_reset_worker import reset_knowledge_base


def run():
    root = tempfile.mkdtemp(prefix='wot_reset_test_')
    try:
        project = os.path.join(root, 'project')
        data = os.path.join(project, 'wotdata')
        os.makedirs(data)
        with open(os.path.join(project, 'wot_api_browser.py'), 'wb') as stream:
            stream.write(b'# test project marker')
        for name in ('config', 'logs', 'client_maps', 'checkpoints'):
            path = os.path.join(data, '_system', name)
            os.makedirs(path)
            with open(os.path.join(path, 'keep.txt'), 'wb') as stream:
                stream.write(name.encode('ascii'))
        # The independent WoT Client res workspace and project res source
        # tree are siblings of wotdata and must survive a knowledge reset.
        client_map = os.path.join(
            project, 'client_res_browser', 'indexes',
            'client_map_manifest.json')
        os.makedirs(os.path.dirname(client_map))
        with open(client_map, 'wb') as stream:
            stream.write(b'{"status":"complete"}')
        project_script = os.path.join(project, 'res', 'scripts', 'keep.py')
        os.makedirs(os.path.dirname(project_script))
        with open(project_script, 'wb') as stream:
            stream.write(b'# user supplied decompiled source')
        for name in ('index.json', 'index.md', 'StaticScripts'):
            path = os.path.join(data, name)
            if name == 'StaticScripts':
                os.makedirs(path)
                with open(os.path.join(path, 'manifest.json'), 'wb') as stream:
                    stream.write(b'{}')
            else:
                with open(path, 'wb') as stream:
                    stream.write(b'{}')
        result = reset_knowledge_base(data)
        assert not os.path.exists(os.path.join(data, 'index.json'))
        assert not os.path.exists(os.path.join(data, 'StaticScripts'))
        for name in ('config', 'logs', 'client_maps'):
            assert os.path.isfile(os.path.join(data, '_system', name, 'keep.txt'))
        assert not os.path.exists(os.path.join(data, '_system', 'checkpoints'))
        assert len(result.get('preserved', [])) == 3
        assert os.path.isfile(client_map)
        assert os.path.isfile(project_script)
        blocked = False
        try:
            reset_knowledge_base(project)
        except ValueError:
            blocked = True
        assert blocked
        print('PASS: clean reset preserves settings/logs/client maps and rejects unsafe roots')
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == '__main__':
    run()
