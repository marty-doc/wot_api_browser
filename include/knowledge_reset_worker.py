# -*- coding: utf-8 -*-
from __future__ import print_function
"""Safely reset generated knowledge while archiving the previous database."""
import datetime
import os
import shutil

PRESERVED_SYSTEM_DIRS = ('config', 'logs', 'client_maps')


def _remove(path):
    if os.path.islink(path) or not os.path.isdir(path):
        os.remove(path)
    else:
        shutil.rmtree(path)


def _unique_backup_path(parent, root_name):
    stamp = datetime.datetime.utcnow().strftime('%Y%m%d_%H%M%S')
    candidate = os.path.join(parent, root_name + '_backup_' + stamp)
    suffix = 1
    while os.path.lexists(candidate):
        candidate = os.path.join(
            parent, root_name + '_backup_' + stamp + '_' + str(suffix))
        suffix += 1
    return candidate


def reset_knowledge_base(wotdata_root):
    """Archive the old wotdata tree, then restore only preserved system folders.

    The target must be the project's own wotdata/ folder next to
    wot_api_browser.py. Project res/ and the installed client are never touched.
    """
    requested_root = os.path.abspath(wotdata_root)
    if os.path.islink(requested_root):
        raise ValueError('Refusing to reset a symbolic-link knowledge folder')
    root = os.path.realpath(requested_root)
    parent = os.path.dirname(root)
    if os.path.basename(root).lower() != 'wotdata':
        raise ValueError('Refusing to reset a folder not named wotdata')
    if not os.path.isfile(os.path.join(parent, 'wot_api_browser.py')):
        raise ValueError('Refusing to reset: wotdata is not beside wot_api_browser.py')

    if not os.path.isdir(root):
        os.makedirs(root)
    system_root = os.path.join(root, '_system')
    if os.path.lexists(system_root) and os.path.islink(system_root):
        raise ValueError('Refusing to reset a symbolic-link _system folder')
    if os.path.lexists(system_root) and not os.path.isdir(system_root):
        raise ValueError('Refusing to reset: _system exists but is not a directory')

    for name in PRESERVED_SYSTEM_DIRS:
        preserved_path = os.path.join(system_root, name)
        if os.path.islink(preserved_path):
            raise ValueError('Refusing to preserve a symbolic-link system directory: ' + name)

    backup_root = _unique_backup_path(parent, os.path.basename(root))
    os.rename(root, backup_root)
    moved_preserved = []
    try:
        os.makedirs(root)
        new_system_root = os.path.join(root, '_system')
        os.makedirs(new_system_root)
        old_system_root = os.path.join(backup_root, '_system')
        for name in PRESERVED_SYSTEM_DIRS:
            source = os.path.join(old_system_root, name)
            if os.path.exists(source):
                destination = os.path.join(new_system_root, name)
                shutil.move(source, destination)
                moved_preserved.append((destination, source))
    except Exception:
        # Put preserved folders back into the archived tree before rollback.
        for destination, source in reversed(moved_preserved):
            try:
                if os.path.exists(destination):
                    if not os.path.isdir(os.path.dirname(source)):
                        os.makedirs(os.path.dirname(source))
                    shutil.move(destination, source)
            except Exception:
                pass
        try:
            if os.path.isdir(root):
                shutil.rmtree(root)
            os.rename(backup_root, root)
        except Exception:
            # Keep the backup path intact for manual recovery if rollback fails.
            raise RuntimeError(
                'Reset failed and automatic rollback was incomplete. '
                'Original data remains at: ' + backup_root)
        raise

    preserved = [
        '_system/' + name for name in PRESERVED_SYSTEM_DIRS
        if os.path.exists(os.path.join(root, '_system', name))
    ]
    return {
        'root': root,
        'backup': backup_root,
        'preserved': preserved,
        'removed': ['Archived previous knowledge tree'],
        'note': (
            'Previous generated knowledge and indexes were archived at %s. '
            'Only _system/config, _system/logs and _system/client_maps were '
            'restored into the clean database. Project res/, the original '
            'game client and the separate WoT Client res component were not '
            'modified.' % backup_root)
    }
