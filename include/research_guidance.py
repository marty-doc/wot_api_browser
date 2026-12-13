# -*- coding: utf-8 -*-
from __future__ import print_function

"""Versioned research policy shared by runtime and resource discovery workers.

This file contains methodology, not claims about the WoT client API. Runtime
findings must be added separately with their own evidence and confidence.
"""

import json
import os
import tempfile
import datetime


GUIDANCE_VERSION = 7

GUIDANCE = {
    'schema_version': GUIDANCE_VERSION,
    'purpose': (
        'Use complete static analysis of project res as the source map, then verify and deepen findings through the running Python/BigWorld client via safe REPL research.'
    ),
    'evidence_rules': [
        'Separate static source findings, runtime REPL observations, documentation, and hypotheses.',
        'Complete recursive static analysis of .py files in project-local wot_api_browser/res before starting runtime REPL research.',
        'Full Scan re-analyzes all project-local res .py files and merges results without deleting prior knowledge.',
        'Scan resumes static and runtime research from their persisted checkpoints.',
        'Knowledge files may be .md, .json, or .jsonl; every individual file must remain at or below 99 MiB.',
        'Never promote a hypothesis or a name-only discovery to a verified behavior claim.',
        'Record provenance: source, module or resource path, observation method, and timestamp.',
        'Use DISCOVERED for names, INSPECTED for safe metadata, and BEHAVIOR_VERIFIED only after a safe controlled test.',
        'When evidence is missing, write UNKNOWN or UNAVAILABLE and state what prevented verification.',
        'Do not infer absence from sys.modules alone; a native engine API may be exposed lazily or through C/C++ bindings.',
        'A sys.modules key whose value is None is an import placeholder, not a loaded module; count it diagnostically but exclude it from deep inspection.',
        'If a module disappears between inventory and inspection, record a bounded diagnostic and do not classify its API as absent.'
    ],
    'static_source_method': [
        'Recursively inspect loose .py source files only beneath project-local wot_api_browser/res, including files outside scripts/ and mods/ named folders.',
        'Parse source without importing or executing client modules. Exclude .pyc, archives and every non-.py resource from this static stage.',
        'Record project-res-relative path, SHA-1, analysis version, line numbers, symbols, imports, inheritance, calls, attributes, assignments, control flow and parse errors.',
        'Treat static references as source evidence only; do not claim that a module is loaded or that a function behaves as its name suggests. Only loose .py files in project-local res/ are in scope; do not scan .pyc, archives or other resource types in this stage.',
        'Write large AST collections as newline-delimited JSONL shards; keep every knowledge artifact at or below 99 MiB.',
        'Full Scan re-analyzes all project-local .py candidates; Scan uses source hashes and checkpoints to resume unfinished work.'
    ],
    'safe_probe_allowlist': [
        'BigWorld.player() may be called only as an explicitly reviewed read-only probe to identify the returned object type and non-sensitive attribute names; never persist live values.',
        'Do not call any other discovered engine function unless a separate probe has been reviewed, justified, bounded, and recorded.'
    ],
    'runtime_safety': [
        'Default to read-only introspection.',
        'Do not invoke arbitrary functions, properties, descriptors, callbacks, constructors, or setters.',
        'Do not enumerate or persist live account, player, authentication, session, or other personal values.',
        'Use a narrowly reviewed allowlist for harmless probes; record every invoked probe and its result.',
        'Keep REPL requests sequential over the existing persistent TCP session.',
        'Stop or checkpoint on timeout, disconnect, malformed response, or resource limit; do not restart or alter the game client.'
    ],
    'discovery_method': [
        'Inventory Python builtins, runtime modules, types, exceptions, and loaded module namespaces.',
        'Inspect module dictionaries and class dictionaries without evaluating arbitrary attributes.',
        'Record callable metadata, documentation strings, signatures when safely available, class bases, and declared members.',
        'Inventory known BigWorld and engine subsystem modules separately from general Python runtime modules.',
        'Track expected core module availability as loaded, importable only after explicit safe review, unavailable, or unknown.',
        'Expand discovery from observed module references, inheritance, imports, callbacks, and subsystem relationships.'
    ],
    'vfs_discovery_method': [
        'Discover VFS top-level namespaces from ResMgr.readDirectory(\'\') when supported; also seed known roots as compatibility fallbacks.',
        'Walk every discovered directory breadth-first and checkpoint each completed directory; do not limit discovery to scripts or Python package names.',
        'Treat ResMgr VFS paths as the runtime-visible resource namespace, distinct from loose files and PKG central-directory candidates on disk.',
        'Record .py, .pyc, .pyd, .dll, .so and .dylib paths as module candidates only; a path does not prove importability, loading, or execution.',
        'Keep resource inventory separate from detailed DataSection inspection. Inspect only supported resource families and preserve errors for unsupported formats.',
        'Preserve original path, extension, directory/file classification, scan source, and evidence status for every discovered resource.'
    ],
    'resource_research_method': [
        'Before decoding a resource, identify the engine subsystem and API evidence that appears to own or consume its type.',
        'Use runtime API findings to guide safe inspection choices, but do not assume an API name proves a file format.',
        'Map resource extensions, virtual paths, package membership, neighboring files, references, and likely consumers.',
        'Treat related files as a resource family; preserve their paths and package provenance.',
        'Prefer format identification and structural inspection before attempting decoding.',
        'Use a decoder only when its format assumptions are supported by evidence or clearly marked experimental.',
        'Preserve original client files; use the project temp directory for copies and retain failed temp data for diagnosis.'
    ],
    'stages': [
        {'order': 1, 'name': 'Project-local Python source analysis', 'goal': 'Recursively analyze every .py source file in project-local wot_api_browser/res before any REPL research.'},
        {'id': 'python_runtime', 'order': 2, 'name': 'Python Runtime Discovery',
         'goal': 'Establish the Python runtime surface and safe introspection capabilities.'},
        {'id': 'bigworld_core', 'order': 3, 'name': 'BigWorld Core Discovery',
         'goal': 'Establish the available BigWorld and engine core API surface.'},
        {'id': 'engine_systems', 'order': 4, 'name': 'Engine Systems Discovery',
         'goal': 'Expand core findings into subsystem APIs and their relationships.'},
        {'id': 'runtime_expansion', 'order': 5, 'name': 'Runtime API Expansion',
         'goal': 'Find additional loaded modules, object relationships, and gaps.'},
        {'id': 'resmgr_inventory', 'order': 6, 'name': 'ResMgr Directory Discovery',
         'goal': 'Discover the VFS root dynamically, walk all visible namespaces, and map resources independently of local Python source files.'},
        {'id': 'resource_classification', 'order': 7, 'name': 'Resource Classification',
         'goal': 'Classify resource families and link them to verified engine evidence.'},
        {'id': 'resource_research', 'order': 8, 'name': 'Resource Research',
         'goal': 'Inspect supported resource content without assuming undocumented formats.'},
        {'id': 'validation', 'order': 9, 'name': 'Validation and Knowledge Build',
         'goal': 'Validate evidence, preserve unknowns, and update the knowledge base.'}
    ],
    'status_vocabulary': {
        'DISCOVERED': 'The name or path was observed.',
        'INSPECTED': 'Safe metadata or structure was inspected.',
        'BEHAVIOR_VERIFIED': 'Behavior was confirmed by a reviewed safe test.',
        'UNKNOWN': 'Evidence is insufficient.',
        'UNAVAILABLE': 'The item could not be accessed in this runtime or scan.'
    }
}


def _atomic_write(path, payload):
    parent = os.path.dirname(path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    fd, temp_path = tempfile.mkstemp(prefix='.guidance_', dir=parent)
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
        backup_path = path + '.previous'
        if os.path.exists(backup_path):
            os.remove(backup_path)
        if os.path.exists(path):
            os.rename(path, backup_path)
        try:
            os.rename(temp_path, path)
            if os.path.exists(backup_path):
                os.remove(backup_path)
        except Exception:
            if os.path.exists(backup_path) and not os.path.exists(path):
                os.rename(backup_path, path)
            raise
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


def load_research_guidance(wotdata_root):
    path = os.path.join(wotdata_root, '_system', 'research_guidance.json')
    try:
        with open(path, 'rb') as stream:
            data = json.loads(stream.read().decode('utf-8'))
        if data.get('schema_version') != GUIDANCE_VERSION:
            return dict(GUIDANCE)
        return data
    except Exception:
        return dict(GUIDANCE)


def _load_runtime_api_context(wotdata_root):
    """Summarize already-saved runtime API knowledge for downstream workers."""
    modules = []
    priority = [
        'BigWorld', 'ResMgr', 'Math', 'GUI', 'Keys', 'Physics',
        'SoundGroups', 'PlayerEvents', 'Account', 'Avatar', 'Vehicle',
        'Arena', 'Items', 'Helpers', 'Constants', 'runtime.modules'
    ]
    try:
        folders = sorted(os.listdir(wotdata_root))
    except Exception:
        folders = []
    for folder in folders:
        if folder.startswith('_') or folder in ('resources', 'index.json'):
            continue
        folder_path = os.path.join(wotdata_root, folder)
        if not os.path.isdir(folder_path):
            continue
        try:
            filenames = sorted(os.listdir(folder_path))
        except Exception:
            continue
        for filename in filenames:
            if not filename.endswith('.json') or filename.endswith('.previous'):
                continue
            path = os.path.join(folder_path, filename)
            try:
                with open(path, 'rb') as stream:
                    record = json.loads(stream.read().decode('utf-8'))
            except Exception:
                continue
            module_name = record.get('module')
            symbols = record.get('symbols')
            if (not module_name or not isinstance(symbols, list) or
                    (not symbols and not record.get('dependencies'))):
                continue
            names = []
            for symbol in symbols:
                if not isinstance(symbol, dict):
                    continue
                name = symbol.get('qualified_name') or symbol.get('name')
                if name:
                    names.append({
                        'name': str(name)[:300],
                        'kind': str(symbol.get('kind', 'unknown'))[:80],
                        'verification_status': str(
                            symbol.get('verification_status', 'UNKNOWN'))[:40]
                    })
                if len(names) >= 40:
                    break
            modules.append({
                'module': str(module_name),
                'status': str(record.get('status', 'UNKNOWN')),
                'symbol_count': len(symbols),
                'dependency_count': len(record.get('dependencies', [])),
                'unknown_count': len(record.get('unknowns', [])),
                'symbols': names,
                'last_researched_utc': record.get('last_researched_utc')
            })
            break
    priority_map = dict((name, index) for index, name in enumerate(priority))
    modules.sort(key=lambda item: (
        priority_map.get(item.get('module'), len(priority)),
        item.get('module', '').lower()))
    modules = modules[:60]
    core_names = set(priority)
    return {
        'source': 'saved_wotdata_runtime_module_records',
        'module_count': len(modules),
        'core_modules': [
            item for item in modules if item.get('module') in core_names
        ],
        'modules': modules
    }


def write_research_guidance(wotdata_root):
    system_root = os.path.join(wotdata_root, '_system')
    if not os.path.isdir(system_root):
        os.makedirs(system_root)
    data = dict(GUIDANCE)
    data['generated_utc'] = datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    data['runtime_api_context'] = _load_runtime_api_context(wotdata_root)
    json_path = os.path.join(system_root, 'research_guidance.json')
    md_path = os.path.join(system_root, 'research_guidance.md')
    _atomic_write(json_path, json.dumps(
        data, ensure_ascii=True, sort_keys=True, indent=2).encode('utf-8'))

    lines = [
        '# Research Guidance',
        '',
        'Version: %d' % GUIDANCE_VERSION,
        '',
        'This is a methodology document, not a list of verified API facts.',
        'Workers must consult it before classifying or investigating resources.',
        '',
        '## Discovery stages'
    ]
    for stage in GUIDANCE['stages']:
        lines.append(u'%d. **%s** — %s' % (
            stage['order'], stage['name'], stage['goal']))
    context = data.get('runtime_api_context', {})
    lines.extend(['', '## Runtime API context for later research', ''])
    lines.append('Source: %s; modules summarized: %d.' % (
        context.get('source', 'UNKNOWN'), context.get('module_count', 0)))
    lines.append('These are saved runtime observations, not proof of behavior.')
    for module in context.get('modules', []):
        lines.append('')
        lines.append(u'### %s — %s' % (
            module.get('module', 'UNKNOWN'), module.get('status', 'UNKNOWN')))
        lines.append('Symbols: %d; relationships: %d; unknowns: %d.' % (
            module.get('symbol_count', 0), module.get('dependency_count', 0),
            module.get('unknown_count', 0)))
        for symbol in module.get('symbols', []):
            lines.append('- %s (%s; %s)' % (
                symbol.get('name', 'UNKNOWN'), symbol.get('kind', 'unknown'),
                symbol.get('verification_status', 'UNKNOWN')))
    lines.extend(['', '## Research methodology'])
    for section, heading in (
            ('evidence_rules', 'Evidence rules'),
            ('static_source_method', 'Static source analysis method'),
            ('safe_probe_allowlist', 'Explicitly reviewed safe probes'),
            ('runtime_safety', 'Runtime safety'),
            ('discovery_method', 'Discovery method'),
            ('vfs_discovery_method', 'Runtime VFS discovery method'),
            ('resource_research_method', 'Resource research method')):
        lines.extend(['', '## ' + heading, ''])
        for item in GUIDANCE[section]:
            lines.append('- ' + item)
    lines.extend(['', '## Status vocabulary', ''])
    for key in sorted(GUIDANCE['status_vocabulary']):
        lines.append(u'- **%s** — %s' % (
            key, GUIDANCE['status_vocabulary'][key]))
    lines.append('')
    try:
        unicode_type = unicode
    except NameError:
        unicode_type = str
    normalized_lines = []
    for line in lines:
        if isinstance(line, unicode_type):
            normalized_lines.append(line)
        elif isinstance(line, bytes):
            normalized_lines.append(line.decode('utf-8', 'replace'))
        else:
            normalized_lines.append(unicode_type(line))
    _atomic_write(md_path, (u'\n'.join(normalized_lines)).encode('utf-8'))
    return json_path
