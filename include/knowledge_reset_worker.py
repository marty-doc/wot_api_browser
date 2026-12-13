# -*- coding: utf-8 -*-
from __future__ import print_function
"""Safely clear generated knowledge while preserving app settings and client maps."""
import os
import shutil

PRESERVED_SYSTEM_DIRS = ('config', 'logs', 'client_maps')


def _remove(path):
    if os.path.islink(path) or not os.path.isdir(path):
        os.remove(path)
    else:
        shutil.rmtree(path)


def reset_knowledge_base(wotdata_root):
    """Delete generated knowledge/checkpoints only; keep settings, logs and res maps.

    The target must be the project's own wotdata/ folder next to wot_api_browser.py.
    The game client and project-local res/ source tree are never touched.
    """
    root = os.path.realpath(os.path.abspath(wotdata_root))
    parent = os.path.dirname(root)
    if os.path.basename(root).lower() != 'wotdata':
        raise ValueError('Refusing to reset a folder not named wotdata')
    if not os.path.isfile(os.path.join(parent, 'wot_api_browser.py')):
        raise ValueError('Refusing to reset: wotdata is not beside wot_api_browser.py')
    if os.path.islink(os.path.abspath(wotdata_root)):
        raise ValueError('Refusing to reset a symbolic-link knowledge folder')
    if not os.path.isdir(root):
        os.makedirs(root)

    removed = []
    for name in os.listdir(root):
        if name == '_system':
            continue
        path = os.path.join(root, name)
        _remove(path)
        removed.append(name)

    system_root = os.path.join(root, '_system')
    if not os.path.isdir(system_root):
        os.makedirs(system_root)
    if os.path.islink(system_root):
        raise ValueError('Refusing to reset a symbolic-link _system folder')
    for name in os.listdir(system_root):
        if name in PRESERVED_SYSTEM_DIRS:
            preserved_path = os.path.join(system_root, name)
            if os.path.islink(preserved_path):
                raise ValueError('Refusing to preserve a symbolic-link system directory: ' + name)
            continue
        _remove(os.path.join(system_root, name))
        removed.append('_system/' + name)

    return {
        'root': root,
        'removed': removed,
        'preserved': ['_system/' + name for name in PRESERVED_SYSTEM_DIRS
                      if os.path.exists(os.path.join(system_root, name))],
        'note': 'Project res/scripts, original game client and client resource maps were not modified.'
    }
