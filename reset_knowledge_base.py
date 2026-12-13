# -*- coding: utf-8 -*-
from __future__ import print_function
import os
import sys

from include.knowledge_reset_worker import reset_knowledge_base


def _read_answer():
    try:
        return raw_input('Type RESET to clear generated knowledge: ')
    except NameError:
        return input('Type RESET to clear generated knowledge: ')


def main():
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wotdata')
    print('This removes generated knowledge files and scan checkpoints.')
    print('It preserves wotdata/_system/config, logs and client_maps.')
    print('It does NOT modify res/, the original game client or its resources.')
    if _read_answer().strip() != 'RESET':
        print('Cancelled; no files were changed.')
        return 1
    result = reset_knowledge_base(root)
    print('Knowledge reset complete: %s' % result.get('root'))
    print('Preserved: %s' % ', '.join(result.get('preserved', [])))
    print('Removed entries: %d' % len(result.get('removed', [])))
    print(result.get('note', ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
