# -*- coding: utf-8 -*-
from __future__ import print_function
"""Ordered top-down WoT client research plan (Python 2.7 compatible)."""
import datetime
import json
import os
import tempfile

PLAN_VERSION = 5
MAX_FILE_BYTES = 99 * 1024 * 1024

# Full Scan stops at live architecture and path inventory. It does not analyze
# source files or leaf resources. State-specific work is never forced.
PHASES = [
    {'id': 'runtime_baseline', 'order': 1,
     'title': 'Process and embedded runtime',
     'scope': 'Process ID and executable path reported by embedded sys.executable, Python version/platform, process context, sys.path and already-loaded sys.modules',
     'method': 'Read-only live REPL inventory; records process context → embedded Python runtime → sys.modules; no unloaded client modules are imported',
     'automatic': True, 'requires_repl': True, 'requires': [],
     'outputs': ['runtime_environment', 'loaded_module_inventory']},
    {'id': 'native_engine', 'order': 2,
     'title': 'Loaded modules and exported names',
     'scope': 'Already-loaded Python and native modules, module namespace names, runtime types, classes and safe structural metadata',
     'method': 'Enumerate sys.modules and module dictionaries; do not invoke arbitrary callables or evaluate descriptors',
     'automatic': True, 'requires_repl': True, 'requires': ['runtime_baseline'],
     'outputs': ['module_records', 'module_member_inventory']},
    {'id': 'component_registries', 'order': 3,
     'title': 'Component and entity registries',
     'scope': 'scripts/components.xml and scripts/entities.xml DataSection child hierarchy, names, indices and child counts',
     'method': 'Open only these whitelisted structural registries; do not read scalar leaf values',
     'automatic': True, 'requires_repl': True, 'requires': ['native_engine'],
     'outputs': ['component_registry_tree', 'entity_registry_tree']},
    {'id': 'vfs_inventory', 'order': 4,
     'title': 'VFS directories and file paths',
     'scope': 'Virtual roots, directories, immediate entries, file paths, extensions and package/archive names',
     'method': 'Serialized ResMgr.readDirectory/isDir/isFile traversal; never open, copy, parse or decode leaf files; exclude client-root mods/ and res_mods/',
     'automatic': True, 'requires_repl': True,
     'requires': ['runtime_baseline', 'native_engine'],
     'outputs': ['vfs_directories', 'vfs_file_inventory']}
]

def _now():
    return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')


def _atomic(path, payload):
    if len(payload) > MAX_FILE_BYTES:
        raise ValueError('Research plan exceeds 99 MiB')
    parent = os.path.dirname(path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    fd, temp_path = tempfile.mkstemp(prefix='.research_plan_', dir=parent)
    try:
        stream = os.fdopen(fd, 'wb')
        try:
            stream.write(payload)
            stream.flush()
            try:
                os.fsync(stream.fileno())
            except Exception:
                pass
        finally:
            stream.close()
        if os.path.exists(path):
            os.remove(path)
        os.rename(temp_path, path)
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


def initialize_plan(wotdata_root, scan_mode='full'):
    """Create/update the plan without deleting findings or user annotations."""
    index_root = os.path.join(os.path.abspath(wotdata_root), '_index')
    if not os.path.isdir(index_root):
        os.makedirs(index_root)
    path = os.path.join(index_root, 'research_plan.json')
    previous = {}
    if scan_mode != 'full' and os.path.isfile(path):
        try:
            with open(path, 'rb') as stream:
                old_payload = json.loads(stream.read().decode('utf-8'))
            previous = dict((row.get('id'), row) for row in
                            old_payload.get('phases', [])
                            if isinstance(row, dict) and row.get('id'))
        except Exception:
            previous = {}
    payload = {
        'schema_version': PLAN_VERSION,
        'scan_mode': scan_mode,
        'updated_utc': _now(),
        'max_file_bytes': MAX_FILE_BYTES,
        'execution_policy': 'strictly_sequential_top_down',
        'layer_policy': {
            'traversal': 'breadth_first_within_each_source',
            'same_level_rule': 'finish every discovered sibling at the current depth before scheduling any child at a greater depth',
            'advance_condition': 'all nodes at the current level are settled or explicitly classified as coverage gaps; interrupted, failed and partially inspected nodes remain resumable',
            'relationship_rule': 'create hierarchy only from observed containment, import, inheritance, reference or other typed evidence; never invent sibling or parent links',
            'dynamic_expansion': True,
            'persist_node_status': True,
            'persist_level_counters': True,
            'shared_dispatcher': True,
            'worker_scopes': ['runtime', 'vfs', 'static_scripts', 'static_res', 'contracts', 'resources'],
            'worker_barriers': 'all lower-depth siblings must settle before deeper tasks; contracts priority zero must settle before resource priorities',
            'resume_rule': 'discovered, queued, inspecting and partial tasks remain open; explicit errors and unsupported outcomes are terminal coverage gaps'
        },
        'phases': []
    }
    for phase in PHASES:
        row = dict(phase)
        old_row = previous.get(row.get('id'), {})
        row['status'] = old_row.get(
            'status', 'pending' if row.get('automatic') else 'pending_user_state')
        row['started_utc'] = old_row.get('started_utc', '')
        row['completed_utc'] = old_row.get('completed_utc', '')
        row['details'] = old_row.get('details', {})
        payload['phases'].append(row)
    _atomic(path, json.dumps(payload, ensure_ascii=True, indent=2,
                             sort_keys=True).encode('utf-8'))
    return path


def update_phase(wotdata_root, phase_id, status, details=None):
    """Update one phase while preserving the other phase states."""
    index_root = os.path.join(os.path.abspath(wotdata_root), '_index')
    path = os.path.join(index_root, 'research_plan.json')
    try:
        with open(path, 'rb') as stream:
            payload = json.loads(stream.read().decode('utf-8'))
    except Exception:
        initialize_plan(wotdata_root)
        with open(path, 'rb') as stream:
            payload = json.loads(stream.read().decode('utf-8'))
    found = False
    for row in payload.get('phases', []):
        if row.get('id') != phase_id:
            continue
        found = True
        row['status'] = status
        row['details'] = dict(details or {})
        if status == 'running' and not row.get('started_utc'):
            row['started_utc'] = _now()
        if status in ('complete', 'complete_with_errors', 'skipped',
                      'blocked', 'partial'):
            row['completed_utc'] = _now()
        break
    if not found:
        raise KeyError('Unknown research phase: ' + phase_id)
    payload['updated_utc'] = _now()
    _atomic(path, json.dumps(payload, ensure_ascii=True, indent=2,
                             sort_keys=True).encode('utf-8'))
    return path
