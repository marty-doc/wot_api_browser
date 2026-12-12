# -*- coding: utf-8 -*-
from __future__ import print_function

import json
import os
import shutil
import tempfile

from dictionary_worker import ClientDictionaries


def run_tests():
    root = tempfile.mkdtemp(prefix='wot_dictionary_test_')
    try:
        store = ClientDictionaries(root)
        store.observe_type('test.uint', value=3, source='test', path='a')
        store.observe_type('test.uint', value=17, source='test', path='b',
                           allowed_values=['A', 'B', 'A'],
                           confirmed_minimum=0, confirmed_maximum=255,
                           confirmed_required_values=['A'])
        with open(os.path.join(root, '_dictionaries', 'data_types.json'), 'rb') as stream:
            data = json.loads(stream.read().decode('utf-8'))
        assert len(data['records']) == 1
        row = data['records'][0]
        assert row['observed_minimum'] == 3
        assert row['observed_maximum'] == 17
        assert row['confirmed_minimum'] == 0
        assert row['confirmed_maximum'] == 255
        assert row['allowed_values'] == ['A', 'B']
        assert row['required_values'] == ['A']

        store.observe_file('.pyc', 'scripts/a.pyc', 100,
                           source='test', occurrences=25)
        store.observe_file('.pyc', 'scripts/a.pyc', 100,
                           source='test', occurrences=25)
        with open(os.path.join(root, '_dictionaries', 'file_types.json'), 'rb') as stream:
            data = json.loads(stream.read().decode('utf-8'))
        assert len(data['records']) == 1
        assert data['records'][0]['occurrences'] == 25

        first = store.observe_unknown('binary', 'unknown A', 'same family',
                                      'a.bin', '.bin', 64, '01020304')
        second = store.observe_unknown('binary', 'unknown B', 'same family',
                                       'b.bin', '.bin', 64, '01020304')
        assert first == second
        with open(os.path.join(root, '_dictionaries', 'unknown_registry.json'), 'rb') as stream:
            data = json.loads(stream.read().decode('utf-8'))
        assert len(data['records']) == 1
        assert data['records'][0]['occurrences'] == 2
        assert len(data['records'][0]['examples']) == 2
        return True
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == '__main__':
    run_tests()
    print('Dictionary worker self-tests passed.')
