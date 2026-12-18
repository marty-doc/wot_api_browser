# -*- coding: utf-8 -*-
from __future__ import print_function
import os
import sys

from include.knowledge_reset_worker import reset_knowledge_base


def _read_answer():
    try:
        return raw_input('Type RESET to archive old knowledge and create a clean database: ')
    except NameError:
        return input('Type RESET to archive old knowledge and create a clean database: ')


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wotdata')
    print('The current wotdata folder will be renamed to a timestamped backup.')
    print('A new empty wotdata folder will be created.')
    print('It preserves wotdata/_system/config, logs and client_maps in the new folder.')
    print('Project res/, the original game client and WoT Client res are not modified.')
    if _read_answer().strip() != 'RESET':
        print('Cancelled; no files were changed.')
        return 1
    result = reset_knowledge_base(root)
    print('Clean knowledge database created: %s' % result.get('root'))
    print('Previous database backup: %s' % result.get('backup'))
    print('Preserved: %s' % ', '.join(result.get('preserved', [])))
    print(result.get('note', ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
