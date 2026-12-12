# -*- coding: utf-8 -*-
from __future__ import print_function

import os
import shutil
import tempfile
import zipfile

from pkg_scanner import scan_packages


def main():
    root = tempfile.mkdtemp(prefix='wot_pkg_test_')
    try:
        package_dir = os.path.join(root, 'res', 'packages')
        if not os.path.isdir(package_dir):
            os.makedirs(package_dir)
        pkg_path = os.path.join(package_dir, 'scripts.pkg')
        archive = zipfile.ZipFile(pkg_path, 'w', zipfile.ZIP_STORED)
        try:
            archive.writestr('scripts/client/example.pyc', 'compiled')
            archive.writestr('scripts/client/config.xml', '<root/>')
        finally:
            archive.close()
        blocked = False
        try:
            scan_packages(root, os.path.join(root, 'should_not_write.json'))
        except ValueError:
            blocked = True
        assert blocked, 'Package scanner must reject output inside the original client root.'
        assert not os.path.exists(os.path.join(root, 'should_not_write.json'))
        output = os.path.join(root, 'wotdata', '_system', 'packages_index.json')
        result = scan_packages(root, output)
        assert result['package_count'] == 1
        assert result['packages'][0]['format'] == 'zip'
        assert result['packages'][0]['file_count'] == 2
        assert os.path.isfile(output)
        assert os.path.isfile(pkg_path)
        print('PASS: .pkg ZIP inventory; source archive preserved; no extraction.')
    finally:
        shutil.rmtree(root)


if __name__ == '__main__':
    main()
