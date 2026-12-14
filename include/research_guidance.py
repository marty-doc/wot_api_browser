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


GUIDANCE_VERSION = 18

GUIDANCE = {
    'schema_version': GUIDANCE_VERSION,
    'purpose': (
        'Research the WoT client strictly top-down: establish the live Python/runtime and native engine surface, map VFS, analyze project-local scripts, then inspect contracts/resources and deepen symbol-level evidence.'
    ),
    'evidence_rules': [
        'Separate static source findings, runtime REPL observations, documentation, and hypotheses.',
        'Start each Full Scan with the already-running client: inventory Python runtime, native engine modules and VFS before analyzing lower-level project-local scripts and resources.',
        'Full Scan executes the ordered research plan from runtime/native/VFS to project-local res/scripts, remaining Python source, network contracts and resource details. It re-analyzes all source candidates and merges results; it does not erase prior knowledge.',
        'Scan resumes the current ordered phase from its checkpoint; later phases do not start until the preceding phase is complete.',
        'Within every phase, traverse breadth-first by hierarchy depth: discover and inspect every sibling at the current level before descending into any child level. Do not finish one branch deeply while peer nodes at the same level remain uninspected.',
        'The current level is settled only when each discovered node has a terminal inspection result or an explicit coverage-gap classification. Interrupted, queued, inspecting, failed, partial, and referenced-but-unverified nodes remain pending and must be resumed before advancing.',
        'Expand the relationship tree dynamically only from observed evidence. Preserve multiple incoming links, cycles, provenance, and unresolved references; do not fabricate parent/child or sibling relationships to make the tree look complete.',
        'Knowledge files may be .md, .json, or .jsonl; every individual file must remain at or below 99 MiB.',
        'Never promote a hypothesis or a name-only discovery to a verified behavior claim.',
        'Record provenance: source, module or resource path, observation method, and timestamp.',
        'Use DISCOVERED for names, INSPECTED for safe metadata, and BEHAVIOR_VERIFIED only after a safe controlled test.',
        'When evidence is missing, write UNKNOWN or UNAVAILABLE and state what prevented verification.',
        'Do not infer absence from sys.modules alone; a native engine API may be exposed lazily or through C/C++ bindings.',
        'A sys.modules key whose value is None is an import placeholder, not a loaded module; count it diagnostically but exclude it from deep inspection.',
        'If a module disappears between inventory and inspection, record a bounded diagnostic and do not classify its API as absent.',
        'Never research, document, introspect, recommend, or invoke BigWorld.quit, BigWorld.restartGame, BigWorld.disconnect, BigWorld.resetEntityManager, or BigWorld.clearAllSpaces; filter these names from static and runtime API results.'
    ],
    'static_source_method': [
        'Recursively inspect the exported project-local wot_api_browser/res/scripts tree first, then all remaining loose .py/.pyc files and Python members of .pkg archives beneath project-local wot_api_browser/res.',
        'Within each source scope, process files breadth-first by path depth: complete all candidate files at one directory depth before processing files in deeper directories. Keep deterministic alphabetical ordering within the same depth.',
        'Parse source without importing or executing client modules. Decompile supported Python 2.7 .pyc files in TEMP only; inspect .py/.pyc members of .pkg archives read-only.',
        'Record project-res-relative path, SHA-1, analysis version, line numbers, symbols, imports, inheritance, calls, attributes, assignments, control flow and parse errors. Normalize an optional leading res/ prefix in .pkg member paths. Prefer the loose exported script when the same normalized logical path and bytes also occur in a .pkg; retain the package occurrence as a source alias to the canonical record.',
        'Treat static references as source evidence only; do not claim that a module is loaded or that a function behaves as its name suggests. Scan only loose .py/.pyc and Python members of .pkg archives; do not execute them.',
        'Write large AST collections as newline-delimited JSONL shards; keep every knowledge artifact at or below 99 MiB.',
        'After static analysis, index each canonical source record in its package/topic JSONL shard using artifact pointers; never copy full AST payloads into multiple topics.',
        'When .py and .pyc representations of the same logical module produce identical normalized decoded source (line endings normalized), keep one canonical analysis record and retain the alternate file as an alias with its own raw hash; keep both when decoded source differs or bytecode cannot be decompiled.',
        'Full Scan re-analyzes all project-local Python candidates and .pkg members; Scan uses source hashes and checkpoints to resume unfinished work.',
        'Do not create static symbols, call records, attribute records, or runtime API records for the forbidden BigWorld lifecycle/reset functions.'
    ],
    'safe_probe_allowlist': [
        'BigWorld.player() may be called only as an explicitly reviewed read-only probe to identify the returned object type and non-sensitive attribute names; never persist live values.',
        'Signature-only zero-argument TypeError probes are limited to ResMgr.isFile, ResMgr.isDir, ResMgr.openSection, ResMgr.resolveToAbsolutePath, BigWorld.isKeyDown, BigWorld.wg_getHardPointMatrix, BigWorld.wg_collideSegment and BigWorld.getGraphicsSetting.',
        'Run those probes only after runtime/VFS, static scripts and resource research. Inspect already-loaded native callables only; skip Python functions, methods and constructors; supply no dummy argument values.',
        'A zero-argument call is permitted only for the explicit read-only allowlist and only when the docstring does not already expose a signature. Save raw TypeError and traceback metadata without frame locals.',
        'Do not call any other discovered engine function unless a separate probe has been reviewed, justified, bounded, and recorded.',
        'The following BigWorld functions are permanently excluded from research and execution: quit, restartGame, disconnect, resetEntityManager, clearAllSpaces.'
    ],
    'runtime_safety': [
        'Default to read-only introspection.',
        'Do not invoke arbitrary functions, properties, descriptors, callbacks, constructors, or setters.',
        'Do not enumerate or persist live account, player, authentication, session, or other personal values.',
        'Use a narrowly reviewed allowlist for harmless probes; record every invoked probe and its result.',
        'Keep REPL requests sequential over the existing persistent TCP session.',
        'Never generate or send a REPL expression that invokes BigWorld.quit, BigWorld.restartGame, BigWorld.disconnect, BigWorld.resetEntityManager, or BigWorld.clearAllSpaces.',
        'Stop or checkpoint on timeout, disconnect, malformed response, or resource limit; do not restart or alter the game client.'
    ],
    'discovery_method': [
        'Inventory only already-loaded Python builtins, runtime modules, types, exceptions, and module namespaces; do not import unloaded modules during discovery.',
        'Inspect module dictionaries and class dictionaries without evaluating arbitrary attributes.',
        'Record callable metadata, documentation strings, signatures when safely available, class bases, and declared members.',
        'Inventory known BigWorld and engine subsystem modules separately from general Python runtime modules.',
        'Track expected core module availability as loaded, not loaded at scan, unavailable, or unknown; do not import modules to test availability.',
        'Expand discovery from observed module references, inheritance, imports, callbacks, and subsystem relationships.'
    ],
    'resource_research_method': [
        'Before decoding a resource, identify the engine subsystem and API evidence that appears to own or consume its type.',
        'Use runtime API findings to guide safe inspection choices, but do not assume an API name proves a file format. Preserve successful Python 2.7 .pyc decompilations as .py files in the project-local res tree; never overwrite a different existing source file, and deduplicate the retained source against its bytecode origin.',
        'Discover the VFS root dynamically, recursively enumerate every reachable namespace breadth-first, and retain known roots as fallback coverage; finish every directory at the current depth before processing child directories. Map extensions, virtual paths, package membership, neighboring files, references, and likely consumers.',
        'Completely exclude the client-root VFS directories mods/ and res_mods/ and all descendants from VFS directory discovery, VFS package indexing, runtime module inventory, resource classification, decoding, and knowledge output. Do not exclude legitimate nested folders such as scripts/client/gui/mods.',
        'Treat related files as a resource family; preserve their paths and package provenance.',
        'Parse .def files into structured entity contracts: preserve entity name, parent candidates, Implements interfaces, Properties fields (Type, Flags, Persistent, DatabaseLength), and ClientMethods/CellMethods/BaseMethods argument metadata. Do not infer unknown field semantics.',
        'Parse entities.xml into a complete path/tag/attribute registry and link it to the .def entities; preserve unknown tags and values as observed structure.',
        'Run .def and entities.xml contract extraction before model/texture/GUI/audio binary detail processing; store structured contracts under NetworkContracts and link the original text artifact.',
        'Copy each selected supported resource from the original Game res into project-local wot_api_browser/res and verify it before inspection. All resource decoding and local analysis must read the project copy only; the original installation is a read-only copy source. Deduplicate identical logical paths, preserve alternate source provenance, and flag size/CRC conflicts for review rather than silently decoding duplicates.',
        'Prefer format identification and structural inspection before attempting decoding.',
        'Use a decoder only when its format assumptions are supported by evidence or clearly marked experimental.',
        'Keep original client files read-only. Use project-local res as the durable resource copy and TEMP only as decoder staging; retain failed TEMP data for diagnosis.',
    ],
    'stages': [
        {'id': 'runtime_baseline', 'order': 1, 'name': 'Runtime and Client Baseline',
         'goal': 'Establish Python 2.7, process/build metadata, sys.path, built-ins and loaded module inventory.'},
        {'id': 'native_engine', 'order': 2, 'name': 'Native Engine APIs',
         'goal': 'Inspect BigWorld, ResMgr, Math, GUI, Physics, input/audio and native extensions before source-level details.'},
        {'id': 'vfs_inventory', 'order': 3, 'name': 'VFS and Archive Topology',
         'goal': 'Enumerate reachable virtual roots, directories, files and package membership.'},
        {'id': 'python_source', 'order': 4, 'name': 'Python Client Implementation',
         'goal': 'Analyze project-local res/scripts first, then all other loose Python source/bytecode and .pkg Python members.'},
        {'id': 'network_contracts', 'order': 5, 'name': 'Entity and Network Contracts',
         'goal': 'Parse .def, entities.xml, interfaces, replicated properties and RPC declarations.'},
        {'id': 'resource_details', 'order': 6, 'name': 'Resource Formats and Dependencies',
         'goal': 'Inspect DataSection/XML, models, geometry, textures, GUI, audio, maps, effects and unknown formats.'},
        {'id': 'cross_references', 'order': 7, 'name': 'Cross-Layer Architecture',
         'goal': 'Connect script implementations, native APIs, entity contracts, resource consumers and event/call flows.'},
        {'id': 'api_signatures', 'order': 8, 'name': 'API Signatures and Binding Errors',
         'goal': 'Use Python code metadata and native docstrings first; run only reviewed read-only TypeError probes.'},
        {'id': 'live_states', 'order': 9, 'name': 'State-Specific Live Objects',
         'goal': 'Inspect only the state voluntarily presented by the user; never force login, hangar or battle transitions.'},
        {'id': 'diagnostics_docs', 'order': 10, 'name': 'Tracebacks, Documentation and Coverage',
         'goal': 'Attach redacted diagnostics and versioned documentation; track unsupported and unresolved areas.'}
    ],
    'knowledge_hierarchy': [
        {'order': 0, 'id': '00_runtime_environment', 'goal': 'Establish executable, client build, Python 2.7 runtime, platform, paths, builtins and loaded modules.'},
        {'order': 1, 'id': '01_cpp_core', 'goal': 'Inspect native BigWorld/Core modules, types, engine subsystems and safe binding metadata.'},
        {'order': 2, 'id': '02_vfs_inventory', 'goal': 'Map every reachable VFS root, directory, file, package member and resource provenance; exclude client-root mods/ and res_mods/.'},
        {'order': 3, 'id': '03_python_scripts', 'goal': 'Analyze project-local res/scripts first, then remaining project-local Python source and package members; retain canonical source records and package aliases.'},
        {'order': 4, 'id': '04_network_contracts', 'goal': 'Parse .def, entities.xml, interfaces, inheritance, replicated properties, flags and RPC signatures.'},
        {'order': 5, 'id': '05_data_resources', 'goal': 'Inspect structured data and supported resource formats only after the VFS and script/contract layers.'},
        {'order': 6, 'id': '06_live_runtime', 'goal': 'Observe safe structural metadata for only the state voluntarily presented by the user.'},
        {'order': 7, 'id': '07_execution_flows', 'goal': 'Connect source call sites, imports, events, callbacks, UI flows, resource consumers and network flows.'},
        {'order': 8, 'id': '08_api_reference', 'goal': 'Deepen canonical symbols with signatures, defaults, descriptors, inheritance, constants and exception evidence.'},
        {'order': 9, 'id': '09_memory_diagnostics', 'goal': 'Use bounded, read-only stack and object diagnostics only to answer concrete unresolved questions.'},
        {'order': 10, 'id': '10_external_documentation', 'goal': 'Attach versioned official and community references with explicit provenance and client-build applicability.'},
        {'order': 11, 'id': '11_unknowns_coverage', 'goal': 'Track unresolved symbols, inaccessible namespaces, unsupported formats, failures, hypotheses and coverage gaps.'}
    ],
    'signature_research_method': [
        'For Python functions, inspect func_code (Python 2.7) or __code__ where available; record co_argcount, co_kwonlyargcount only if present, co_varnames for argument names, defaults, varargs flags, filename and first line. Distinguish positional arguments from local variables and do not treat bytecode metadata as proof of runtime behavior.',
        'For C/C++ callables, first inspect the callable type, __name__, __doc__ and safe metadata already present in module/class dictionaries. Parse Boost.Python docstrings and overload blocks when present.',
        'A TypeError caused by Boost.Python overload resolution can reveal candidate C++ signatures (for example, a did-not-match-C++-signature block or expected-argument/type message). Preserve the exact error text, parser version and target identity as evidence.',
        'Never mass-call discovered functions with missing or dummy arguments. An incomplete call is permitted only for a manually reviewed, explicitly read-only target whose binding rejects invalid arity before entering native code; the allowlist, reason, arguments, timeout and result must be recorded.',
        'If the target is not proven safe, create a signature candidate task and stop at docstring/static metadata. A successful call, ambiguous exception or timeout is not a signature confirmation.',
        'Do not use constructors, setters, callbacks, network methods, file mutations, state transitions or unknown engine functions as signature probes.'
    ],
    'traceback_research_method': [
        'Capture exception type and message using sys.exc_info(); retain traceback.format_exc() and traceback.extract_tb() output with target, stage and timestamp.',
        'For a controlled TypeError, parse the exception message for argument counts, accepted types and Boost.Python overload signatures; keep the raw message alongside normalized parsed fields.',
        'Traceback frames can expose tb_frame.f_code, tb_lineno and f_locals. Persist frame names, file/line metadata and a whitelist of non-sensitive local variable names/types only.',
        'Never serialize arbitrary f_locals, player/account/session values, credentials, tokens, chat text or live game-state values. Redact values by default.',
        'An error message is evidence about that specific attempted call and runtime build; it is not automatically a complete or stable API contract.'
    ],
    'coverage_rules': [
        'The hierarchy is a knowledge taxonomy, not a claim that every domain is reachable in every client state. Mark each topic as not_started, discovered, inspected, partial, blocked, unsupported or verified.',
        'Keep separate coverage for client build, runtime state, VFS namespace, package archive, Python source set and resource format. Record totals, completed counts, excluded counts, errors and truncation.',
        'sys.modules contains only modules loaded at that moment; sys.builtin_module_names is not a complete list of all native extensions. Neither is a complete module catalogue.',
        'GC APIs expose GC-tracked Python objects, not every native object or every object in the process. Avoid unbounded gc.get_objects and recursive referrer dumps.',
        'Do not use ctypes for arbitrary memory reads, native function calls or process mutation. It is not a safe general discovery mechanism.',
        'BigWorld.entities and live service objects are state- and visibility-dependent; do not claim they represent every server-side or client-side entity.',
        'Do not persist live personal/account/session values. Store types, member names, structural metadata and redacted diagnostics only.',
        'A missing observation is UNKNOWN or UNAVAILABLE unless the relevant namespace and scan path were demonstrably complete.'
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
            lines.append(u'- %s (%s; %s)' % (
                symbol.get('name', 'UNKNOWN'), symbol.get('kind', 'unknown'),
                symbol.get('verification_status', 'UNKNOWN')))
    lines.extend(['', '## Top-down knowledge hierarchy', ''])
    for layer in GUIDANCE['knowledge_hierarchy']:
        lines.append('%d. **%s** — %s' % (
            layer['order'], layer['id'], layer['goal']))
    lines.extend(['', '## Research methodology'])
    for section, heading in (
            ('evidence_rules', 'Evidence rules'),
            ('static_source_method', 'Static source analysis method'),
            ('safe_probe_allowlist', 'Explicitly reviewed safe probes'),
            ('runtime_safety', 'Runtime safety'),
            ('discovery_method', 'Discovery method'),
            ('resource_research_method', 'Resource research method'),
            ('signature_research_method', 'Signature research method'),
            ('traceback_research_method', 'Traceback research method'),
            ('coverage_rules', 'Coverage rules')):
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
