# -*- coding: utf-8 -*-
from __future__ import print_function

"""Hard exclusions shared by every research stage (Python 2.7 compatible)."""

EXCLUDED_CLIENT_ROOTS = ('mods', 'res_mods')
FORBIDDEN_BIGWORLD_CALLS = (
    'quit',
    'restartgame',
    'disconnect',
    'resetentitymanager',
    'clearallspaces',
)


def is_excluded_vfs_path(path):
    """Exclude only top-level client modification roots and their descendants."""
    try:
        try:
            unicode_type = unicode
        except NameError:
            unicode_type = str
        if isinstance(path, bytes):
            path = path.decode('utf-8', 'replace')
        value = path if isinstance(path, unicode_type) else unicode_type(path)
    except Exception:
        value = ''
    value = value.replace('\\', '/').strip('/')
    parts = [part.lower() for part in value.split('/') if part and part != '.']
    return bool(parts and (parts[0] in EXCLUDED_CLIENT_ROOTS or '..' in parts))


def is_forbidden_bigworld_target(target):
    """Match the explicitly forbidden BigWorld API names, including imports."""
    try:
        try:
            unicode_type = unicode
        except NameError:
            unicode_type = str
        if isinstance(target, bytes):
            target = target.decode('utf-8', 'replace')
        value = (target if isinstance(target, unicode_type) else
                 unicode_type(target)).strip()
    except Exception:
        return False
    while value.endswith('()'):
        value = value[:-2]
    value = value.lower()
    if value.startswith('bigworld.'):
        value = value.split('.', 1)[1]
    return value in FORBIDDEN_BIGWORLD_CALLS
