# -*- coding: utf-8 -*-
from __future__ import print_function
"""Ordered top-down WoT client research plan (Python 2.7 compatible)."""
import datetime
import json
import os
import tempfile

PLAN_VERSION = 4
MAX_FILE_BYTES = 99 * 1024 * 1024

# Runtime discovery is deliberately first. Static source is analyzed only after
# the live engine/VFS surface has been inventoried. State-specific work is never
# forced: the user must put the client into a state voluntarily.
PHASES = [
    {'id': 'runtime_baseline', 'order': 1,
     'title': 'Runtime and client baseline',
     'scope': 'Python 2.7, executable/build, platform, sys.path, builtins, sys.modules, loaded native modules',
     'method': 'read-only REPL inventory; no imports of unloaded client modules',
     'automatic': True, 'requires_repl': True, 'requires': [], 'outputs': ['runtime_environment.json', 'runtime_modules']},
    {'id': 'native_engine', 'order': 2,
     'title': 'Native BigWorld and engine APIs',
     'scope': 'BigWorld, ResMgr, Math, GUI, Physics, Keys, sound and Wargaming/Lesta extensions',
     'method': 'module dictionaries, native types, docstrings, safe metadata and reviewed read-only probes',
     'automatic': True, 'requires_repl': True, 'requires': ['runtime_baseline'], 'outputs': ['native_module_records', 'native_types', 'native_signatures']},
    {'id': 'vfs_inventory', 'order': 3,
     'title': 'Virtual filesystem and archive topology',
     'scope': 'VFS roots, directories, files, PKG membership, path provenance and resource families',
     'method': 'read-only ResMgr traversal; mods/ and res_mods/ roots excluded',
     'automatic': True, 'requires_repl': True, 'requires': ['runtime_baseline', 'native_engine'], 'outputs': ['vfs_map', 'directory_records', 'package_members']},
    {'id': 'python_source', 'order': 4,
     'title': 'Python client implementation',
     'scope': 'Project-local res/scripts first, then all other .py/.pyc files under project-local res and Python members of .pkg',
     'method': 'static AST and Python 2.7 bytecode analysis; never import or execute client scripts',
     'automatic': True, 'requires_repl': False, 'requires': ['vfs_inventory'], 'source_priority': ['res/scripts', 'remaining_res_python', 'pkg_python_members'], 'deduplicate': 'same_logical_path_and_content_hash', 'outputs': ['StaticScripts/manifest.json', 'topic_source_indexes']},
    {'id': 'network_contracts', 'order': 5,
     'title': 'Entity definitions and network contracts',
     'scope': '.def schemas, entities.xml, interfaces, Properties, Client/Cell/Base methods and replication flags',
     'method': 'schema parsing and cross-reference to Python implementations',
     'automatic': True, 'requires_repl': False, 'requires': ['python_source'], 'outputs': ['entity_def_schemas', 'entities_xml_registry', 'rpc_contracts']},
    {'id': 'resource_details', 'order': 6,
     'title': 'Resource formats and dependencies',
     'scope': 'DataSection/XML, models, visual_processed, primitives_processed, DDS, GUI, audio, maps, effects and unknown formats',
     'method': 'format identification, bounded decoding and references to consumers',
     'automatic': True, 'requires_repl': False, 'requires': ['network_contracts'], 'outputs': ['resource_artifacts', 'resource_dependencies', 'unknown_formats']},
    {'id': 'cross_references', 'order': 7,
     'title': 'Cross-layer architecture and execution flows',
     'scope': 'imports, inheritance, call sites, callbacks, event subscriptions, UI transitions, resource loaders and RPC flows',
     'method': 'join source, runtime, VFS, resource and .def evidence without copying canonical artifacts',
     'automatic': True, 'requires_repl': False, 'requires': ['resource_details'], 'outputs': ['cross_layer_relationships']},
    {'id': 'api_signatures', 'order': 8,
     'title': 'Symbol-level API and signatures',
     'scope': 'Python code signatures, native docstrings, overloads, descriptors, defaults, exceptions and constants',
     'method': 'metadata first; narrowly allowlisted binding-level TypeError probes only',
     'automatic': True, 'requires_repl': True, 'requires': ['cross_references'], 'outputs': ['signature_candidates', 'reviewed_signature_evidence']},
    {'id': 'live_states', 'order': 9,
     'title': 'State-specific live objects',
     'scope': 'login, hangar, battle, replay/observer and UI/controller instances',
     'method': 'inspect only the state currently presented by the user; never enter battle or change game mode',
     'automatic': False, 'requires_repl': True, 'requires': ['api_signatures'], 'outputs': ['state_specific_object_metadata']},
    {'id': 'diagnostics_docs', 'order': 10,
     'title': 'Tracebacks, documentation and unresolved questions',
     'scope': 'bounded stack metadata, official/community references, unsupported formats and coverage gaps',
     'method': 'redacted diagnostics, source provenance and explicit UNKNOWN/UNAVAILABLE statuses',
     'automatic': True, 'requires_repl': False, 'requires': ['api_signatures'], 'outputs': ['redacted_diagnostics', 'documentation_refs', 'coverage_gaps']}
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
