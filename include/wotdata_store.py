# -*- coding: utf-8 -*-
"""Bounded JSON/Markdown/JSONL knowledge store for static and read-only REPL research."""
from __future__ import print_function
import datetime, hashlib, json, os, re, shutil, threading, time

from research_exclusions import is_excluded_vfs_path, is_forbidden_bigworld_target
from knowledge_taxonomy import KnowledgeTaxonomy
from research_graph import ResearchGraph

MAX_FILE_BYTES = 99 * 1024 * 1024
MAX_RESOURCE_RECORDS = 0  # 0 means unlimited resource path records
MAX_INDEX_FLUSH_BATCH = 64
MAX_DIAGNOSTIC_SHARD_BYTES = 8 * 1024 * 1024

def _u(value):
    try:
        typ = unicode
    except NameError:
        typ = str
    if value is None:
        return u''
    if isinstance(value, typ):
        return value
    try:
        return typ(value, 'utf-8', 'replace')
    except Exception:
        try:
            return typ(str(value), 'utf-8', 'replace')
        except Exception:
            return u'<unavailable>'

def _now():
    return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')

def _hash(value):
    if not isinstance(value, bytes):
        value = _u(value).encode('utf-8', 'replace')
    return hashlib.sha1(value).hexdigest()

def _slug(value):
    value = re.sub(u'[^A-Za-z0-9_.-]+', u'_', _u(value)).strip(u'._')
    return value[:72] or u'unnamed'

def _read_bounded(path, limit, chunk_size=1024 * 1024):
    """Read a bounded file without asking Python 2 to preallocate the full limit."""
    size = os.path.getsize(path)
    if size > limit:
        raise ValueError('File exceeds configured limit (%d bytes): %s' % (
            limit, path))
    chunks = []
    remaining = size
    with open(path, 'rb') as stream:
        while remaining:
            chunk = stream.read(min(chunk_size, remaining))
            if not chunk:
                raise IOError('Unexpected end of file while reading: ' + path)
            chunks.append(chunk)
            remaining -= len(chunk)
    return b''.join(chunks)



class WotDataStore(object):
    """One coherent module/topic with JSON, Markdown and optional JSONL shards."""
    def __init__(self, root, max_file_bytes=MAX_FILE_BYTES, progress_callback=None):
        self.root = os.path.abspath(root)
        self.progress_callback = progress_callback
        self.limit = min(int(max_file_bytes), MAX_FILE_BYTES)
        self.lock = threading.RLock()
        self._pending_index = set()
        self._module_status_cache = None
        if not os.path.isdir(self.root):
            os.makedirs(self.root)
        self.index_json = os.path.join(self.root, 'index.json')
        self.index_md = os.path.join(self.root, 'index.md')
        if not os.path.isfile(self.index_json):
            self._atomic(self.index_json, self._dump({
                'schema_version': 2, 'markdown_format_version': 1,
                'database_name': 'WoT Client Knowledge',
                'created_utc': _now(), 'updated_utc': _now(),
                'policy': {'max_file_size_bytes': self.limit,
                           'formats': ['json', 'md', 'jsonl'], 'evidence_required': True,
                           'client_access': 'project_res_read_only_plus_read_only_REPL'},
                'modules': [], 'counts': {'modules': 0, 'symbols': 0,
                'resources': 0, 'findings': 0, 'unknowns': 0, 'pending_tasks': 0}}))
        if not os.path.isfile(self.index_md):
            self._atomic(self.index_md, (
                '# WoT Client Knowledge\n\n'
                'Persistent, evidence-based knowledge from static project source and the running client.\n\n'
                '## Rules\n\n'
                '- Full Scan inventories the live process/runtime, loaded modules, structural registries and VFS names through read-only REPL calls.\n'
                '- Never close, restart, or change the game state.\n'
                '- Store concise findings, not copies of scripts, XML or binary assets.\n'
                '- Knowledge uses JSON and Markdown records; large collections may use JSONL shards.\n'
                '- Every individual knowledge file is limited to 99 MiB.\n'
                '- Preserve historical findings and evidence; a Full Scan creates a fresh traversal and never resumes old queues.\n'
            ).encode('utf-8'))
        self.index_dirty_path = os.path.join(self.root, '_system', 'index_dirty.json')
        self._report_progress('WOTDATA_INIT_INDEX_CHECK_START: validating index metadata.')
        needs_rebuild = os.path.isfile(self.index_dirty_path)
        index_check_error = ''
        try:
            current_index = self._read(self.index_json, {}, hydrate_jsonl=False)
            if int(current_index.get('schema_version', 0) or 0) < 2:
                needs_rebuild = True
            if int(current_index.get('markdown_format_version', 0) or 0) < 1:
                needs_rebuild = True
        except Exception as exc:
            needs_rebuild = True
            index_check_error = _u(exc)
        self._report_progress(
            'WOTDATA_INIT_INDEX_CHECK_DONE: rebuild_required=%s%s' %
            (needs_rebuild, '; error=' + index_check_error if index_check_error else ''))
        if needs_rebuild:
            self._report_progress('WOTDATA_INIT_REBUILD_START: rebuilding knowledge index.')
            rebuild_started = time.time()
            self.rebuild_index()
            self._report_progress(
                'WOTDATA_INIT_REBUILD_DONE: completed in %.1f seconds.' %
                (time.time() - rebuild_started))
        else:
            self._report_progress('WOTDATA_INIT_REBUILD_SKIPPED: index is current.')
        self._report_progress('WOTDATA_INIT_TAXONOMY_START: loading knowledge taxonomy.')
        taxonomy_started = time.time()
        try:
            self.taxonomy = KnowledgeTaxonomy(self.root, self.limit)
            self.taxonomy_error = ''
            self._report_progress(
                'WOTDATA_INIT_TAXONOMY_DONE: loaded in %.1f seconds.' %
                (time.time() - taxonomy_started))
        except Exception as exc:
            self.taxonomy = None
            self.taxonomy_error = _u(exc)
            self._report_progress('WOTDATA_INIT_TAXONOMY_FAILED: %s' % self.taxonomy_error)
        self._report_progress('WOTDATA_INIT_GRAPH_START: loading research graph.')
        graph_started = time.time()
        try:
            self.research_graph = ResearchGraph(self.root)
            self.research_graph_error = ''
            self._graph_dirty = False
            self._report_progress(
                'WOTDATA_INIT_GRAPH_DONE: loaded in %.1f seconds.' %
                (time.time() - graph_started))
        except Exception as exc:
            self.research_graph = None
            self.research_graph_error = _u(exc)
            self._graph_dirty = False
            self._report_progress('WOTDATA_INIT_GRAPH_FAILED: %s' % self.research_graph_error)
        self._report_progress('WOTDATA_INIT_READY: store constructor completed.')

    def _ingest_runtime_environment_graph(self):
        """Join sys.path, built-in names and import-hook registries to runtime nodes."""
        graph = self.research_graph
        folder, environment_path, markdown_path = self._paths('RuntimeEnvironment')
        try:
            environment_data = self._read(environment_path, self._default('RuntimeEnvironment'))
        except Exception:
            environment_data = {}
        findings = environment_data.get('findings', []) or []
        environment = {}
        for finding in reversed(findings):
            if isinstance(finding, dict) and isinstance(
                    finding.get('runtime_environment'), dict):
                environment = finding.get('runtime_environment')
                break
        if not environment:
            return {'builtins': 0, 'search_paths': 0, 'import_hooks': 0}
        core_path = os.path.join(
            self.root, '_system', 'runtime_discovery',
            'core_module_inventory.json')
        try:
            core_inventory = self._read(core_path, {})
        except Exception:
            core_inventory = {}
        inventory_truncated = bool(core_inventory.get('inventory_truncated'))
        graph.supersede_outgoing('root:runtime', ['REFERENCES', 'SEARCHES'])
        loaded_module_names = set()
        for node in graph.nodes.values():
            source_id = _u(node.get('source_id'))
            if source_id.startswith('runtime.module:'):
                loaded_module_names.add(source_id[len('runtime.module:'):])
        builtin_count = 0
        for name in environment.get('builtin_module_names', []) or []:
            name = _u(name).strip()
            if not name:
                continue
            loaded = name in loaded_module_names
            status = ('BUILTIN_LOADED' if loaded else
                      'UNKNOWN_INCOMPLETE_INVENTORY' if inventory_truncated else
                      'NOT_LOADED_AT_SCAN')
            builtin_id = 'runtime.builtin_module:' + name
            graph.supersede_outgoing(builtin_id, ['REFERENCES'])
            graph.add_node(
                builtin_id, name, 'builtin_module', 'runtime', status,
                {'loaded_in_sys_modules': loaded,
                 'inventory_truncated': inventory_truncated},
                'Name reported by sys.builtin_module_names; load state checked separately against sys.modules.')
            graph.add_edge(
                'root:runtime', builtin_id, 'REFERENCES',
                'sys.builtin_module_names contains %s.' % name,
                source='live_REPL', status='OBSERVED')
            if loaded:
                graph.add_edge(
                    builtin_id, 'runtime.module:' + name, 'REFERENCES',
                    'The same module name was independently observed in sys.modules.',
                    source='live_REPL', status='OBSERVED')
            builtin_count += 1
        core_count = 0
        for group_name in ('core_modules', 'python_runtime_modules'):
            for item in core_inventory.get(group_name, []) or []:
                if not isinstance(item, dict):
                    continue
                name = _u(item.get('name')).strip()
                if not name:
                    continue
                status = _u(item.get('status') or 'UNKNOWN')
                core_id = 'runtime.core_module:' + name
                graph.supersede_outgoing(core_id, ['REFERENCES'])
                graph.add_node(
                    core_id, name, 'core_module_candidate', 'runtime', status,
                    {'path': _u(item.get('path')),
                     'inventory_group': group_name,
                     'inventory_truncated': inventory_truncated},
                    'Core/runtime module candidate recorded from the live sys.modules inventory.')
                graph.add_edge(
                    'root:runtime', core_id, 'REFERENCES',
                    'Core module inventory recorded status %s for %s.' % (
                        status, name),
                    source='live_REPL', status='OBSERVED')
                if status == 'LOADED' and name in loaded_module_names:
                    graph.add_edge(
                        core_id, 'runtime.module:' + name, 'REFERENCES',
                        'Core module inventory and sys.modules inventory agree that this module is loaded.',
                        source='live_REPL', status='OBSERVED')
                core_count += 1
        path_count = 0
        for index, value in enumerate(environment.get('sys_path', []) or []):
            path_value = _u(value).replace('\\', '/').strip()
            if not path_value:
                continue
            path_id = 'runtime.search_path:%04d:%s' % (index, path_value)
            graph.supersede_outgoing(path_id, ['REFERENCES'])
            graph.add_node(
                path_id, path_value, 'python_search_path', 'runtime',
                'INSPECTED', {'index': int(index)},
                'Entry observed in sys.path during read-only REPL inspection.')
            graph.add_edge(
                'root:runtime', path_id, 'SEARCHES',
                'sys.path[%d] = %s' % (index, path_value),
                source='live_REPL', status='OBSERVED')
            normalized = path_value.replace('\\', '/').strip('/')
            vfs_id = 'vfs.path:' + normalized
            if graph.node_id(vfs_id) in graph.nodes:
                graph.add_edge(
                    path_id, vfs_id, 'REFERENCES',
                    'sys.path entry exactly matches a path independently listed by ResMgr.readDirectory.',
                    source='cross_reference', status='OBSERVED')
            path_count += 1
        hook_count = 0
        for registry_name, field_name in (
                ('sys.meta_path', 'sys_meta_path'),
                ('sys.path_hooks', 'sys_path_hooks')):
            hooks = environment.get(field_name, []) or []
            registry_id = 'runtime.importer_registry:' + registry_name
            graph.supersede_outgoing(registry_id, ['CONTAINS'])
            graph.add_node(
                registry_id, registry_name, 'importer_registry',
                'runtime', 'INSPECTED',
                {'count': len(hooks)},
                'Read-only snapshot of the Python import hook registry.')
            graph.add_edge(
                'root:runtime', registry_id, 'CONTAINS',
                '%s contained %d entries at scan time.' % (
                    registry_name, len(hooks)),
                source='live_REPL', status='OBSERVED')
            for hook in hooks:
                if not isinstance(hook, dict):
                    continue
                index = int(hook.get('index', 0) or 0)
                type_name = _u(hook.get('type') or 'unknown').strip()
                hook_id = 'runtime.import_hook:%s:%04d:%s' % (
                    registry_name, index, type_name)
                graph.supersede_outgoing(hook_id, ['INSTANCE_OF'])
                graph.add_node(
                    hook_id, type_name, 'import_hook', 'runtime',
                    'INSPECTED',
                    {'registry': registry_name, 'index': index,
                     'doc': _u(hook.get('doc'))[:1500]},
                    'Hook type obtained from type() without invoking the hook.')
                graph.add_edge(
                    registry_id, hook_id, 'CONTAINS',
                    '%s[%d] has runtime type %s.' % (
                        registry_name, index, type_name),
                    source='live_REPL', status='OBSERVED')
                if type_name and type_name != 'unknown':
                    graph.add_edge(
                        hook_id, 'runtime.symbol:' + type_name,
                        'INSTANCE_OF',
                        'The hook object type() result was %s.' % type_name,
                        source='live_REPL', status='OBSERVED')
                hook_count += 1
        return {'builtins': builtin_count, 'core_candidates': core_count,
                'search_paths': path_count, 'import_hooks': hook_count}

    def _ingest_static_research_graph(self):
        """Join parsed project-local Python records into the same evidence graph."""
        graph = self.research_graph
        static_root = os.path.join(self.root, 'StaticScripts')
        state_path = os.path.join(static_root, 'scan_state.json')
        files_root = os.path.join(static_root, 'files')
        if not os.path.isfile(state_path) or not os.path.isdir(files_root):
            return {'sources': 0, 'symbols': 0, 'relationships': 0}
        try:
            state = self._read(state_path, {})
        except Exception:
            return {'sources': 0, 'symbols': 0, 'relationships': 0}
        entries = state.get('files', {})
        if not isinstance(entries, dict):
            return {'sources': 0, 'symbols': 0, 'relationships': 0}
        records = []
        module_lookup = {}

        def _add_unique(mapping, key, value):
            if not key:
                return
            values = mapping.setdefault(key, [])
            if value not in values:
                values.append(value)

        if state.get('complete'):
            graph.supersede_outgoing('root:static', ['CONTAINS'])
        for key in sorted(entries):
            item = entries.get(key)
            if not isinstance(item, dict):
                continue
            record_id = _u(item.get('record_id')).strip().lower()
            source_path = _u(item.get('source_path') or key).replace('\\', '/').strip('/')
            if (len(record_id) != 40 or
                    any(char not in '0123456789abcdef' for char in record_id) or
                    not source_path or os.path.isabs(source_path) or
                    '..' in source_path.split('/') or
                    is_excluded_vfs_path(source_path)):
                continue
            record_path = os.path.join(files_root, record_id + '.json')
            if not os.path.isfile(record_path):
                continue
            try:
                record = self._read(record_path, {})
            except Exception:
                continue
            module_name = _u(record.get('module_name') or
                os.path.splitext(os.path.basename(source_path))[0]).strip()
            status = _u(record.get('status') or item.get('status') or 'UNKNOWN')
            source_id = 'static.source:' + source_path
            graph.supersede_outgoing(source_id)
            graph.supersede_outgoing_prefix('static.symbol:' + source_path + '::')
            graph.add_node(
                source_id, source_path, 'static_python_source', 'static',
                status,
                {'module_name': module_name,
                 'source_type': _u(record.get('source_type') or item.get('source_type')),
                 'package_path': _u(record.get('package_path') or item.get('package_path')),
                 'sha1': _u(record.get('sha1') or item.get('sha1')),
                 'record_id': record_id},
                'Project-local res Python source was parsed or explicitly recorded by the static scanner.')
            graph.add_edge(
                'root:static', source_id, 'CONTAINS',
                'StaticScripts scan_state references this source record: ' + source_path,
                source='static_AST', status='OBSERVED_STATIC')
            records.append((record_id, source_path, module_name))
            module_key = module_name.lower()
            _add_unique(module_lookup, module_key, source_id)
            logical_path = os.path.splitext(source_path)[0].replace('\\', '/')
            path_parts = [part for part in logical_path.split('/') if part]
            for offset in range(len(path_parts)):
                dotted_name = '.'.join(path_parts[offset:]).lower()
                _add_unique(module_lookup, dotted_name, source_id)
        symbol_lookup = {}
        symbol_count = 0
        for record_id, source_path, module_name in records:
            source_id = 'static.source:' + source_path
            record_path = os.path.join(files_root, record_id + '.json')
            try:
                record = self._read(record_path, {})
            except Exception:
                continue
            for symbol in record.get('symbols', []) or []:
                if not isinstance(symbol, dict):
                    continue
                qname = _u(symbol.get('qualified_name') or symbol.get('name')).strip()
                if not qname:
                    continue
                symbol_id = 'static.symbol:' + source_path + '::' + qname
                graph.add_node(
                    symbol_id, qname, _u(symbol.get('kind') or 'unknown'),
                    'static', _u(symbol.get('verification_status') or
                                 record.get('status') or 'SOURCE_PARSED'),
                    {'source_path': source_path,
                     'line': int(symbol.get('line', 0) or 0),
                     'arguments': symbol.get('arguments', []),
                     'defaults': symbol.get('defaults', []),
                     'bases': symbol.get('bases', []),
                     'docstring': _u(symbol.get('docstring'))[:3000]},
                    'Symbol declaration extracted from parsed project-local Python source.')
                graph.add_edge(
                    source_id, symbol_id, 'DECLARES',
                    'AST declaration at %s:%s.' % (
                        source_path, int(symbol.get('line', 0) or 0)),
                    source='static_AST', status='OBSERVED_STATIC')
                for lookup_key in (qname.lower(),
                                   (module_name + '.' + qname).lower()):
                    _add_unique(symbol_lookup, lookup_key, symbol_id)
                symbol_count += 1
        relationship_count = 0
        for record_id, source_path, module_name in records:
            source_id = 'static.source:' + source_path
            record_path = os.path.join(files_root, record_id + '.json')
            try:
                record = self._read(record_path, {})
            except Exception:
                continue
            relation_rows = list(record.get('relationships', []) or [])
            relation_rows.extend(record.get('calls', []) or [])
            for relation in relation_rows:
                if not isinstance(relation, dict):
                    continue
                relation_type = _u(relation.get('relation_type')).upper().strip()
                if relation_type not in ('IMPORTS', 'INHERITS', 'CALLS'):
                    continue
                source_name = _u(relation.get('source_name') or module_name).strip()
                target_name = _u(relation.get('target_name')).strip()
                if not target_name:
                    continue
                if source_name.lower() in (module_name.lower(),
                        os.path.splitext(os.path.basename(source_path))[0].lower()):
                    relation_source_id = source_id
                else:
                    local_source_name = source_name
                    module_prefix = module_name + '.'
                    if local_source_name.lower().startswith(module_prefix.lower()):
                        local_source_name = local_source_name[len(module_prefix):]
                    local_source_id = ('static.symbol:' + source_path + '::' +
                                       local_source_name)
                    if graph.node_id(local_source_id) in graph.nodes:
                        relation_source_id = local_source_id
                    else:
                        source_candidates = (
                            symbol_lookup.get((module_name + '.' + source_name).lower(), []) or
                            symbol_lookup.get(source_name.lower(), []))
                        if len(source_candidates) == 1:
                            relation_source_id = source_candidates[0]
                        else:
                            relation_source_id = (
                                'static.reference:source:' + module_name + ':' +
                                source_name)
                            graph.add_node(
                                relation_source_id, source_name,
                                'source_scope_reference', 'static',
                                'AMBIGUOUS_REFERENCE' if len(source_candidates) > 1
                                else 'REFERENCED_NOT_VERIFIED',
                                {'module_name': module_name,
                                 'candidate_symbols': source_candidates[:50]},
                                'Static relationship source scope could not be uniquely mapped to a declaration.')
                if relation_type == 'IMPORTS':
                    if target_name.startswith('.'):
                        relative_level = len(target_name) - len(target_name.lstrip('.'))
                        relative_name = target_name[relative_level:]
                        logical_source = os.path.splitext(source_path)[0].replace('\\', '/')
                        package_parts = [part for part in logical_source.split('/')[:-1] if part]
                        if relative_level > 1:
                            package_parts = package_parts[:max(
                                0, len(package_parts) - (relative_level - 1))]
                        if relative_name:
                            package_parts.extend(relative_name.split('.'))
                        normalized_target = '.'.join(package_parts).lower()
                    else:
                        normalized_target = target_name.lower()
                    target_candidates = module_lookup.get(normalized_target, [])
                    if len(target_candidates) == 1:
                        target_id = target_candidates[0]
                    else:
                        target_id = 'static.reference:module:' + target_name
                        graph.add_node(
                            target_id, target_name, 'module_reference',
                            'static',
                            'AMBIGUOUS_REFERENCE' if len(target_candidates) > 1
                            else 'REFERENCED_NOT_VERIFIED',
                            {'reference_kind': 'import',
                             'candidate_sources': target_candidates[:50]},
                            'Import expression found in source; target was not uniquely resolved in the current project inventory.')
                else:
                    local_target_id = ('static.symbol:' + source_path + '::' +
                                       target_name)
                    if graph.node_id(local_target_id) in graph.nodes:
                        target_id = local_target_id
                    else:
                        target_candidates = (
                            symbol_lookup.get(target_name.lower(), []) or
                            symbol_lookup.get((module_name + '.' + target_name).lower(), []))
                        if len(target_candidates) == 1:
                            target_id = target_candidates[0]
                        else:
                            target_id = 'static.reference:symbol:' + target_name
                            graph.add_node(
                                target_id, target_name, 'symbol_reference',
                                'static',
                                'AMBIGUOUS_REFERENCE' if len(target_candidates) > 1
                                else 'REFERENCED_NOT_VERIFIED',
                                {'reference_kind': relation_type.lower(),
                                 'candidate_symbols': target_candidates[:50]},
                                'Static relationship target was named in source but was not uniquely resolved.')
                line_number = int(relation.get('line_number', 0) or 0)
                evidence = _u(relation.get('evidence') or
                              'Static AST relationship.') + ' (%s:%d)' % (
                                  source_path, line_number)
                graph.add_edge(
                    relation_source_id, target_id, relation_type, evidence,
                    source='static_AST', status='OBSERVED_STATIC')
                relationship_count += 1
        return {'sources': len(records), 'symbols': symbol_count,
                'relationships': relationship_count}

    def finalize_research_graph(self):
        """Join static/runtime/VFS evidence and write fresh breadth-first layers."""
        if self.research_graph is None:
            return None
        runtime_counts = self._ingest_runtime_environment_graph()
        static_counts = self._ingest_static_research_graph()
        result = self.research_graph.rebuild_layers()
        result['runtime_ingestion'] = runtime_counts
        result['static_ingestion'] = static_counts
        self.research_graph._write_json(
            os.path.join(self.research_graph.root, 'graph_index.json'), result)
        self._graph_dirty = False
        return result

    def _dump(self, value):
        return _u(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)).encode('utf-8')

    def _hydrate_jsonl(self, data, path):
        """Load JSONL shards referenced by a bounded JSON metadata file."""
        if not isinstance(data, dict):
            return data
        shards = data.pop('jsonl_shards', None)
        data.pop('collection_counts', None)
        if not isinstance(shards, dict):
            return data
        folder = os.path.dirname(path)
        for field, names in shards.items():
            rows = []
            for name in names or []:
                name = _u(name)
                if not name or os.path.basename(name) != name:
                    raise ValueError('Unsafe JSONL shard reference in %s: %s' % (path, name))
                shard_path = os.path.join(folder, name)
                if not os.path.isfile(shard_path):
                    raise IOError('Knowledge JSONL shard is missing: ' + shard_path)
                raw = _read_bounded(shard_path, self.limit)
                if len(raw) > self.limit:
                    raise ValueError('Knowledge JSONL shard exceeds 99 MiB: ' + shard_path)
                for line_number, line in enumerate(raw.splitlines(), 1):
                    if not line.strip():
                        continue
                    try:
                        rows.append(json.loads(line.decode('utf-8')))
                    except Exception as exc:
                        raise ValueError('Invalid JSONL row %d in %s: %s' % (
                            line_number, shard_path, _u(exc)))
            data[field] = rows
        return data

    def _read(self, path, default, hydrate_jsonl=True):
        backup = path + '.bak'
        if not os.path.isfile(path) and os.path.isfile(backup):
            os.rename(backup, path)
        if not os.path.isfile(path):
            return default
        try:
            raw = _read_bounded(path, self.limit)
        except ValueError:
            # A stale/oversized current file must not prevent recovery from
            # the last known-good atomic-write backup.
            if not os.path.isfile(backup):
                raise
            os.remove(path)
            os.rename(backup, path)
            raw = _read_bounded(path, self.limit)
        try:
            data = json.loads(raw.decode('utf-8'))
        except Exception:
            if not os.path.isfile(backup):
                raise
            os.remove(path)
            os.rename(backup, path)
            recovered = _read_bounded(path, self.limit)
            if len(recovered) > self.limit:
                raise ValueError('Backup knowledge file exceeds 99 MB: ' + path)
            data = json.loads(recovered.decode('utf-8'))
        if hydrate_jsonl:
            return self._hydrate_jsonl(data, path)
        return data

    def _atomic(self, path, payload):
        if len(payload) > self.limit:
            raise ValueError('Knowledge file exceeds 99 MB: ' + path)
        folder = os.path.dirname(path)
        if not os.path.isdir(folder):
            os.makedirs(folder)
        tmp, bak = path + '.tmp', path + '.bak'
        with open(tmp, 'wb') as stream:
            stream.write(payload)
            stream.flush()
            try:
                os.fsync(stream.fileno())
            except Exception:
                pass
        if os.path.exists(bak):
            if not os.path.exists(path):
                os.rename(bak, path)
            else:
                os.remove(bak)
        if os.path.exists(path):
            os.rename(path, bak)
        try:
            os.rename(tmp, path)
        except Exception:
            if os.path.exists(bak) and not os.path.exists(path):
                os.rename(bak, path)
            raise
        if os.path.exists(bak):
            os.remove(bak)

    def _paths(self, name):
        if name in ('BigWorld', 'ResMgr'):
            folder = name
        else:
            folder = _slug(name.replace('.', '_')) + '_' + _hash(name)[:8]
        base = os.path.join(self.root, folder)
        return base, os.path.join(base, folder + '.json'), os.path.join(base, folder + '.md')

    def _default(self, name):
        return {'schema_version': 2, 'module': name, 'title': name + ' runtime API',
                'status': 'not_started', 'client_version': None, 'last_researched_utc': None,
                'summary': 'Evidence-based observations from the running client.',
                'symbols': [], 'resources': [], 'findings': [], 'examples': [],
                'dependencies': [], 'unknowns': [], 'evidence': [], 'follow_up_tasks': []}

    def _merge(self, old, new, key_field):
        values = {}
        for row in old or []:
            if isinstance(row, dict):
                key = _u(row.get(key_field) or row.get('id')).strip()
                if key:
                    values[key] = row
        for row in new or []:
            if isinstance(row, dict):
                key = _u(row.get(key_field) or row.get('id')).strip()
                if key:
                    merged = dict(values.get(key, {}))
                    merged.update(row)
                    values[key] = merged
        return [values[key] for key in sorted(values)]

    def _markdown(self, data):
        # Build Markdown exclusively as Unicode.  Python 2 otherwise attempts
        # implicit ASCII conversions when byte strings and Unicode are mixed.
        lines = [u'# ' + _u(data.get('title') or data.get('module')), u'',
                 u'- Module: ' + _u(data.get('module')),
                 u'- Status: ' + _u(data.get('status')),
                 u'- Last researched (UTC): ' + _u(data.get('last_researched_utc')),
                 u'- Symbols: %d' % int(data.get('collection_counts', {}).get('symbols', len(data.get('symbols', [])))),
                 u'- Resources: %d' % int(data.get('collection_counts', {}).get('resources', len(data.get('resources', [])))), u'',
                 u'## Runtime symbols', u'']
        for row in data.get('symbols', []):
            lines.extend([u'### ' + _u(row.get('qualified_name') or row.get('name')), u'',
                          u'- Kind: ' + _u(row.get('kind', 'unknown'))])
            if row.get('signature'):
                lines.append(u'- Signature: ' + _u(row.get('signature')))
            if row.get('evidence'):
                lines.append(u'- Evidence: ' + _u(row.get('evidence')))
            if row.get('doc'):
                lines.extend([u'', _u(row.get('doc'))[:2000]])
            if row.get('attributes'):
                attributes = json.dumps(row.get('attributes'), ensure_ascii=False,
                                         indent=2, sort_keys=True)
                lines.extend([u'', u'Attributes JSON:', _u(attributes)[:8000]])
            lines.append(u'')
        lines.extend([u'## Resource inventory', u''])
        for row in data.get('resources', []):
            path = _u(row.get('path'))
            kind = _u(row.get('kind', 'unknown'))
            extension = _u(row.get('extension'))
            suffix = (u' (' + extension + u')') if extension else u''
            lines.append(u'- %s — %s%s' % (path, kind, suffix))
            if row.get('status'):
                lines.append(u'  - Status: ' + _u(row.get('status')))
            if row.get('summary'):
                lines.append(u'  - Summary: ' + _u(row.get('summary'))[:1200])
            if row.get('package_path'):
                lines.append(u'  - Package: ' + _u(row.get('package_path')))
            if row.get('artifact_path'):
                lines.append(u'  - Artifact: ' + _u(row.get('artifact_path')))
            if row.get('source_sha256'):
                lines.append(u'  - SHA-256: ' + _u(row.get('source_sha256')))
        if not data.get('resources') and not data.get('collection_counts', {}).get('resources'):
            lines.append(u'No resource paths recorded yet.')
        lines.extend([u'', u'## Findings', u''])
        for row in data.get('findings', []):
            claim = row.get('claim') if isinstance(row, dict) else row
            lines.append(u'- ' + _u(claim))
            if isinstance(row, dict):
                for sample in row.get('samples', [])[:30]:
                    lines.append(u'  - %s = %s' % (
                        _u(sample.get('path')), _u(sample.get('value'))[:160]))
        if not data.get('findings') and not data.get('collection_counts', {}).get('findings'):
            lines.append(u'No separate findings recorded yet.')
        lines.extend([u'', u'## Relationships', u''])
        for row in data.get('dependencies', []):
            lines.append(u'- %s — %s → %s (%s)' % (
                _u(row.get('source_name')), _u(row.get('relation_type')),
                _u(row.get('target_name')), _u(row.get('evidence'))))
        if not data.get('dependencies') and not data.get('collection_counts', {}).get('dependencies'):
            lines.append(u'No relationships recorded yet.')
        lines.extend([u'', u'## Unknowns and follow-up', u''])
        for row in data.get('unknowns', []):
            lines.append(u'- Unknown: ' + _u(row))
        for task in data.get('follow_up_tasks', []):
            if isinstance(task, dict):
                lines.append(u'- [%s] %s' % (
                    _u(task.get('status', 'pending')), _u(task.get('title'))))
        lines.extend([u'', u'## Evidence', u''])
        for row in data.get('evidence', []):
            lines.append(u'- %s | %s | %s' % (
                _u(row.get('timestamp_utc')), _u(row.get('classification')),
                _u(row.get('summary'))))
        if data.get('jsonl_shards'):
            lines.extend([u'', u'## Detailed JSONL data', u'',
                          u'Large collections are stored in separate JSONL shard files:'])
            counts = data.get('collection_counts', {})
            for field, names in sorted(data.get('jsonl_shards', {}).items()):
                lines.append(u'- %s: %s records in %s' % (
                    _u(field), int(counts.get(field, 0) or 0),
                    u', '.join(_u(name) for name in names)))
        return (u'\n'.join(lines) + u'\n').encode('utf-8', 'replace')

    def _save(self, name, data, update_index=True):
        folder, jp, mp = self._paths(name)
        data['schema_version'] = 2
        data['module'] = name
        stored = dict(data)
        # Preserve collections that were already written as external JSONL
        # shards. VFS inventory updates replace one directory shard at a time;
        # they must not hydrate or rewrite the complete resource collection.
        shards = dict(data.get('jsonl_shards', {}) or {})
        collection_counts = dict(data.get('collection_counts', {}) or {})
        # If a caller adds rows to a collection that already has shards,
        # append those rows as a new immutable shard instead of allowing
        # _hydrate_jsonl to hide the inline additions on the next read.
        for field in list(shards.keys()):
            values = stored.get(field)
            if not isinstance(values, list) or not values:
                stored[field] = []
                continue
            generation = _hash(_now() + field + self._dump(values))[:10]
            names = list(shards.get(field, []) or [])
            chunk = []
            chunk_bytes = 0
            part = 1
            for value in values:
                line = _u(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':'))).encode('utf-8') + b'\n'
                if len(line) > self.limit:
                    raise ValueError('Single JSONL row exceeds the 99 MiB limit: %s.%s' % (name, field))
                if chunk and chunk_bytes + len(line) > self.limit:
                    shard_name = os.path.basename(jp)[:-5] + '.' + field + '.append.%s.%04d.jsonl' % (generation, part)
                    self._atomic(os.path.join(folder, shard_name), b''.join(chunk))
                    names.append(shard_name)
                    part += 1
                    chunk, chunk_bytes = [], 0
                chunk.append(line)
                chunk_bytes += len(line)
            if chunk:
                shard_name = os.path.basename(jp)[:-5] + '.' + field + '.append.%s.%04d.jsonl' % (generation, part)
                self._atomic(os.path.join(folder, shard_name), b''.join(chunk))
                names.append(shard_name)
            shards[field] = names
            collection_counts[field] = (
                int(collection_counts.get(field, 0) or 0) + len(values))
            stored[field] = []
        stored['jsonl_shards'] = shards
        stored['collection_counts'] = collection_counts
        fields = ('symbols', 'resources', 'findings', 'examples',
                  'dependencies', 'unknowns', 'evidence', 'follow_up_tasks')
        jb, mb = self._dump(stored), self._markdown(stored)
        shard_paths = []
        for names in shards.values():
            for shard_name in names or []:
                if shard_name and os.path.basename(shard_name) == shard_name:
                    shard_paths.append(os.path.join(folder, shard_name))
        if len(jb) > self.limit or len(mb) > self.limit:
            shards = dict(shards)
            collection_counts = dict(collection_counts)
            for field in fields:
                values = stored.get(field)
                if not isinstance(values, list) or not values:
                    continue
                collection_counts[field] = len(values)
                names = []
                chunk = []
                chunk_bytes = 0
                part = 1
                for value in values:
                    line = _u(json.dumps(value, ensure_ascii=False, sort_keys=True,
                                         separators=(',', ':'))).encode('utf-8') + b'\n'
                    if len(line) > self.limit:
                        raise ValueError('Single JSONL row exceeds the 99 MiB limit: %s.%s' % (name, field))
                    if chunk and chunk_bytes + len(line) > self.limit:
                        shard_name = os.path.basename(jp)[:-5] + '.' + field + '.%04d.jsonl' % part
                        shard_path = os.path.join(folder, shard_name)
                        self._atomic(shard_path, b''.join(chunk))
                        names.append(shard_name)
                        shard_paths.append(shard_path)
                        part += 1
                        chunk, chunk_bytes = [], 0
                    chunk.append(line)
                    chunk_bytes += len(line)
                if chunk:
                    shard_name = os.path.basename(jp)[:-5] + '.' + field + '.%04d.jsonl' % part
                    shard_path = os.path.join(folder, shard_name)
                    self._atomic(shard_path, b''.join(chunk))
                    names.append(shard_name)
                    shard_paths.append(shard_path)
                if names:
                    shards[field] = list(shards.get(field, [])) + names
                    collection_counts[field] = (
                        int(collection_counts.get(field, 0) or 0) + len(values))
                stored[field] = []
            stored['jsonl_shards'] = shards
            stored['collection_counts'] = collection_counts
            jb, mb = self._dump(stored), self._markdown(stored)
        if len(jb) > self.limit or len(mb) > self.limit:
            raise ValueError('Module metadata/Markdown exceeds the 99 MiB limit after JSONL partitioning: ' + name)
        if not update_index:
            marker_dir = os.path.dirname(self.index_dirty_path)
            if not os.path.isdir(marker_dir):
                os.makedirs(marker_dir)
            if not os.path.isfile(self.index_dirty_path):
                self._atomic(self.index_dirty_path, self._dump({'dirty': True, 'updated_utc': _now()}))
        self._atomic(jp, jb)
        self._atomic(mp, mb)
        keep = set(os.path.basename(path) for path in shard_paths)
        for names in shards.values():
            for shard_name in names or []:
                keep.add(_u(shard_name))
        prefix = os.path.basename(jp)[:-5] + '.'
        if os.path.isdir(folder):
            for filename in os.listdir(folder):
                if filename.startswith(prefix) and filename.endswith('.jsonl') and filename not in keep:
                    try:
                        os.remove(os.path.join(folder, filename))
                    except Exception:
                        pass
        # Keep the caller's metadata view consistent with the committed
        # shard manifest; index updates must use shard counts, not empty lists.
        data['jsonl_shards'] = shards
        data['collection_counts'] = collection_counts
        for field in shards:
            data[field] = []
        if update_index:
            self._index(name, jp, mp, data)
        else:
            self._pending_index.add(name)
        return jp

    def _index(self, name, jp, mp, data):
        self._index_batch([(name, jp, mp, data)])

    def _write_index(self, index, rows):
        rows.sort(key=lambda item: _u(item.get('id')).lower())
        index['modules'] = rows
        index['schema_version'] = 2
        index['markdown_format_version'] = 1
        policy = index.setdefault('policy', {})
        policy.update({
            'formats': ['json', 'md', 'jsonl'],
            'max_file_size_bytes': self.limit,
            'client_access': 'project_res_read_only_plus_read_only_REPL'
        })
        counts = index.setdefault('counts', {})
        counts.pop('confirmed_facts', None)
        counts.pop('inferred_facts', None)
        counts['modules'] = len(rows)
        for source, target in [('symbol_count', 'symbols'), ('resource_count', 'resources'),
                               ('finding_count', 'findings'), ('unknown_count', 'unknowns'),
                               ('pending_task_count', 'pending_tasks')]:
            counts[target] = sum(int(item.get(source, 0) or 0) for item in rows)
        index['updated_utc'] = _now()
        self._atomic(self.index_json, self._dump(index))
        lines = [u'# WoT Client Knowledge', u'',
            u'Updated: ' + _u(index['updated_utc']), u'', u'## Rules', u'',
            u'- Read-only static source analysis and REPL observations; never close or restart the client.',
            u'- Store concise findings, not copies of scripts, XML or binary assets.',
            u'- Knowledge uses JSON and Markdown records; large collections may use JSONL shards.',
            u'- Every individual knowledge file is limited to 99 MiB (103,809,024 bytes).',
            u'- Full Scan starts a fresh live REPL traversal from the runtime root on every run; legacy traversal checkpoints are ignored.',
            u'- Existing knowledge records are retained as historical evidence; the active scan queue and phase statuses are never resumed.',
            u'', u'## Modules', u'',
            u'| Module | Status | Symbols | Resources | Pending tasks |',
            u'|---|---|---:|---:|---:|']
        for item in rows:
            lines.append(u'| [%s](%s) | %s | %d | %d | %d |' % (
                _u(item.get('id')), _u(item.get('markdown')), _u(item.get('status')),
                int(item.get('symbol_count', 0)), int(item.get('resource_count', 0)),
                int(item.get('pending_task_count', 0))))
        sources = index.get('sources', [])
        if sources:
            lines.extend([u'', u'## Additional research sources', u'',
                u'| Source | Status | Records | Location |',
                u'|---|---|---:|---|'])
            for source in sorted(sources, key=lambda item: _u(item.get('id')).lower()):
                lines.append(u'| %s | %s | %d | %s |' % (
                    _u(source.get('title') or source.get('id')),
                    _u(source.get('status')),
                    int(source.get('record_count', 0) or 0),
                    _u(source.get('path'))))
        self._atomic(self.index_md, (u'\n'.join(lines) + u'\n').encode('utf-8'))

    def purge_resource_extensions(self, extensions):
        """Remove generic resource artifacts for formats handled elsewhere."""
        names = set('Resources.' + _u(ext).lower().lstrip('.')
                    for ext in (extensions or []))
        with self.lock:
            try:
                index = self._read(self.index_json, {})
            except Exception:
                index = {}
            if not isinstance(index, dict):
                index = {}
            old_rows = index.get('modules', [])
            if not isinstance(old_rows, list):
                old_rows = []
            removed_ids = set()
            for item in old_rows:
                if not isinstance(item, dict):
                    continue
                module_id = _u(item.get('id')).strip()
                if not module_id or not any(
                        module_id.lower() == name.lower() or
                        module_id.lower().startswith(name.lower() + '.')
                        for name in names):
                    continue
                removed_ids.add(module_id)
                # Current records use collision-safe hashed module folders;
                # also remove the legacy nested Resources/<extension> folder.
                folder, jp, mp = self._paths(module_id)
                if os.path.isdir(folder):
                    shutil.rmtree(folder)
                else:
                    for path in (jp, mp):
                        if os.path.isfile(path):
                            os.remove(path)
            for name in names:
                legacy_folder = os.path.join(self.root, *name.split('.'))
                if os.path.isdir(legacy_folder):
                    shutil.rmtree(legacy_folder)
            rows = [item for item in old_rows
                    if isinstance(item, dict) and
                    _u(item.get('id')).strip() not in removed_ids and
                    not any(_u(item.get('id')).lower() == name.lower() or
                            _u(item.get('id')).lower().startswith(name.lower() + '.')
                            for name in names)]
            self._write_index(index, rows)
            return True

    def register_external_source(self, source_id, title, path, status,
                                 record_count=0, counts=None, description=''):
        """Register a separately checkpointed dataset in the common KB index."""
        with self.lock:
            try:
                index = self._read(self.index_json, {})
            except Exception:
                index = {}
            if not isinstance(index, dict):
                index = {}
            index.setdefault('schema_version', 2)
            index.setdefault('database_name', 'WoT Client Knowledge')
            index.setdefault('created_utc', _now())
            sources = index.setdefault('sources', [])
            if not isinstance(sources, list):
                sources = []
                index['sources'] = sources
            row = None
            for item in sources:
                if isinstance(item, dict) and _u(item.get('id')) == _u(source_id):
                    row = item
                    break
            if row is None:
                row = {'id': _u(source_id)}
                sources.append(row)
            row.update({
                'title': _u(title), 'path': _u(path), 'status': _u(status),
                'record_count': int(record_count or 0),
                'counts': dict(counts or {}),
                'description': _u(description),
                'updated_utc': _now()
            })
            self._write_index(index, list(index.get('modules', [])))

    def _index_batch(self, updates):
        if not updates:
            return
        try:
            index = self._read(self.index_json, {'schema_version': 2, 'modules': [], 'counts': {}})
        except Exception:
            index = {'schema_version': 2, 'database_name': 'WoT Client Knowledge',
                'created_utc': _now(), 'modules': [], 'counts': {}}
        rows = index.setdefault('modules', [])
        row_by_id = dict(
            (_u(item.get('id')), item) for item in rows
            if isinstance(item, dict) and item.get('id'))
        for name, jp, mp, data in updates:
            relj = os.path.relpath(jp, self.root).replace('\\', '/')
            relm = os.path.relpath(mp, self.root).replace('\\', '/')
            row = row_by_id.get(name)
            if row is None:
                row = {'id': name}
                rows.append(row)
                row_by_id[name] = row
            collection_counts = data.get('collection_counts', {})
            shard_fields = data.get('jsonl_shards', {})
            row.update({'path': relj, 'markdown': relm, 'status': data.get('status'),
                'symbol_count': int(collection_counts.get('symbols', len(data.get('symbols', []))) or 0),
                'resource_count': int(collection_counts.get('resources', len(data.get('resources', []))) or 0),
                'finding_count': int(collection_counts.get('findings', len(data.get('findings', []))) or 0),
                'unknown_count': int(collection_counts.get('unknowns', len(data.get('unknowns', []))) or 0),
                'pending_task_count': self._count_pending_tasks(
                    os.path.dirname(jp),
                    shard_fields.get('follow_up_tasks', []),
                    data.get('follow_up_tasks', []))})
            if self._module_status_cache is not None:
                self._module_status_cache[name] = _u(data.get('status')).lower()
        self._write_index(index, rows)

    def flush_index(self):
        """Refresh the module index in bounded batches.

        A Full Scan can dirty thousands of module records. Loading every
        record into one updates list can exhaust memory after the scan has
        already completed. Commit each small batch and only clear those names
        after its index write succeeds; an interrupted flush remains recoverable.
        """
        with self.lock:
            if not self._pending_index:
                if os.path.isfile(self.index_dirty_path):
                    self.rebuild_index()
                return
            pending = sorted(self._pending_index)
            total = len(pending)
            processed = 0
            for offset in range(0, total, MAX_INDEX_FLUSH_BATCH):
                batch_names = pending[offset:offset + MAX_INDEX_FLUSH_BATCH]
                updates = []
                for name in batch_names:
                    folder, jp, mp = self._paths(name)
                    if os.path.isfile(jp):
                        updates.append((name, jp, mp, self._read(jp, {}, hydrate_jsonl=False)))
                self._index_batch(updates)
                for name in batch_names:
                    self._pending_index.discard(name)
                processed += len(batch_names)
                self._report_progress(
                    'WOTDATA_INDEX_FLUSH_PROGRESS: %d/%d records indexed.' %
                    (processed, total))
            if os.path.isfile(self.index_dirty_path):
                os.remove(self.index_dirty_path)

    def _report_progress(self, message):
        callback = self.progress_callback
        if callback is not None:
            try:
                callback(_u(message))
            except Exception:
                pass

    def _count_pending_tasks(self, folder, shard_names, inline_tasks):
        """Count pending tasks without materializing JSONL shards in memory."""
        pending = sum(
            1 for task in (inline_tasks or [])
            if isinstance(task, dict) and task.get('status', 'pending') == 'pending')
        for shard_name in shard_names or []:
            shard_name = _u(shard_name)
            if not shard_name or os.path.basename(shard_name) != shard_name:
                continue
            shard_path = os.path.join(folder, shard_name)
            try:
                stream = open(shard_path, 'rb')
                try:
                    for line in stream:
                        if not line.strip():
                            continue
                        try:
                            task = json.loads(line.decode('utf-8'))
                        except Exception:
                            continue
                        if isinstance(task, dict) and task.get('status', 'pending') == 'pending':
                            pending += 1
                finally:
                    stream.close()
            except Exception:
                continue
        return pending

    def rebuild_index(self):
        with self.lock:
            started = time.time()
            index_rows = []
            try:
                names = sorted(os.listdir(self.root))
            except Exception:
                names = []
            candidate_count = sum(
                1 for folder_name in names
                if not folder_name.startswith('_') and
                os.path.isdir(os.path.join(self.root, folder_name)) and
                os.path.isfile(os.path.join(self.root, folder_name,
                                            folder_name + '.json'))
            )
            processed = 0
            repaired = 0
            skipped = 0
            self._report_progress(
                'WOTDATA_REBUILD_START: %d module folders to inspect.' % candidate_count
            )
            for folder_name in names:
                folder = os.path.join(self.root, folder_name)
                if not os.path.isdir(folder) or folder_name.startswith('_'):
                    continue
                json_path = os.path.join(folder, folder_name + '.json')
                md_path = os.path.join(folder, folder_name + '.md')
                if not os.path.isfile(json_path):
                    continue
                try:
                    # Index rebuild needs metadata only. Hydrating JSONL here would
                    # load every shard for every module and can exhaust 32-bit Python.
                    data = self._read(json_path, {}, hydrate_jsonl=False)
                    name = _u(data.get('module') or folder_name)
                    collection_counts = data.get('collection_counts', {})
                    if not isinstance(collection_counts, dict):
                        collection_counts = {}
                    shard_fields = data.get('jsonl_shards', {})
                    if not isinstance(shard_fields, dict):
                        shard_fields = {}
                    needs_json_update = data.get('schema_version') != 2 or not data.get('module')
                    data['schema_version'] = 2
                    data['module'] = name
                    if needs_json_update:
                        self._atomic(json_path, self._dump(data))
                    repair_markdown = not os.path.isfile(md_path)
                    if not repair_markdown:
                        try:
                            with open(md_path, 'rb') as markdown_stream:
                                sample = markdown_stream.read(4096)
                            literal_newline = sample.find(b'\n')
                            actual_newline = sample.find(b'\n')
                            repair_markdown = (
                                literal_newline >= 0 and
                                (actual_newline < 0 or literal_newline < actual_newline)
                            )
                        except Exception:
                            repair_markdown = True
                    if repair_markdown:
                        self._atomic(md_path, self._markdown(data))
                        repaired += 1
                    index_rows.append({
                        'id': name,
                        'path': os.path.relpath(json_path, self.root).replace('\\', '/'),
                        'markdown': os.path.relpath(md_path, self.root).replace('\\', '/'),
                        'status': data.get('status'),
                        'symbol_count': int(collection_counts.get('symbols', len(data.get('symbols', []))) or 0),
                        'resource_count': int(collection_counts.get('resources', len(data.get('resources', []))) or 0),
                        'finding_count': int(collection_counts.get('findings', len(data.get('findings', []))) or 0),
                        'unknown_count': int(collection_counts.get('unknowns', len(data.get('unknowns', []))) or 0),
                        'pending_task_count': self._count_pending_tasks(
                            folder, shard_fields.get('follow_up_tasks', []),
                            data.get('follow_up_tasks', []))
                    })
                    if self._module_status_cache is not None:
                        self._module_status_cache[name] = _u(data.get('status')).lower()
                    processed += 1
                    if processed == 1 or processed % 100 == 0 or processed == candidate_count:
                        self._report_progress(
                            'WOTDATA_REBUILD_PROGRESS: %d/%d modules checked; %d Markdown files repaired.' %
                            (processed, candidate_count, repaired)
                        )
                except Exception as exc:
                    skipped += 1
                    self._report_progress(
                        'WOTDATA_REBUILD_MODULE_ERROR: %s: %s' %
                        (folder_name, _u(exc)[:500])
                    )
                    continue
            try:
                rebuilt_index = self._read(self.index_json, {})
            except Exception:
                rebuilt_index = {}
            if not isinstance(rebuilt_index, dict):
                rebuilt_index = {}
            rebuilt_index.setdefault('database_name', 'WoT Client Knowledge')
            rebuilt_index.setdefault('created_utc', _now())
            rebuilt_index.setdefault('counts', {})
            # Keep existing index references for unreadable records; never
            # make a damaged module disappear from the browser tree.
            old_rows = rebuilt_index.get('modules', [])
            row_by_id = dict(
                (_u(item.get('id')), item) for item in old_rows
                if isinstance(item, dict) and item.get('id'))
            for row in index_rows:
                row_by_id[row['id']] = row
            self._write_index(rebuilt_index, list(row_by_id.values()))
            if os.path.isfile(self.index_dirty_path):
                os.remove(self.index_dirty_path)
            self._pending_index.clear()
            self._report_progress(
                'WOTDATA_REBUILD_DONE: %d/%d modules indexed; %d Markdown files repaired; %d modules skipped; %.1f seconds.' %
                (len(index_rows), candidate_count, repaired, skipped, time.time() - started)
            )

    def module_needs_review(self, name):
        """Return True when a saved module is incomplete and should be retried by Scan."""
        name = _u(name).strip()
        with self.lock:
            if self._module_status_cache is None:
                try:
                    index = self._read(self.index_json, {})
                    self._module_status_cache = dict(
                        (_u(item.get('id')), _u(item.get('status')).lower())
                        for item in index.get('modules', [])
                        if isinstance(item, dict) and item.get('id'))
                except Exception:
                    self._module_status_cache = {}
            status = self._module_status_cache.get(name)
            if status is not None:
                return status == 'needs_review'
            folder, jp, mp = self._paths(name)
            if not os.path.isfile(jp):
                return False
            try:
                data = self._read(jp, {})
                status = _u(data.get('status')).lower()
                self._module_status_cache[name] = status
                return status == 'needs_review'
            except Exception:
                return True

    def save_runtime_module(self, item, update_index=True):
        name = _u(item.get('module')).strip()
        if not name:
            return None
        try:
            from dictionary_worker import ClientDictionaries
            dictionaries = ClientDictionaries(self.root)
        except Exception:
            dictionaries = None
        with self.lock:
            folder, jp, mp = self._paths(name)
            data = self._read(jp, self._default(name))
            symbols = []
            for obj in item.get('objects', []):
                if not isinstance(obj, dict):
                    continue
                qname = _u(obj.get('qualified_name') or obj.get('name')).strip()
                if is_forbidden_bigworld_target(qname):
                    continue
                if qname:
                    symbols.append({'id': qname, 'qualified_name': qname,
                        'name': _u(obj.get('name')), 'kind': _u(obj.get('kind', 'unknown')),
                        'module': _u(obj.get('module') or name),
                        'signature': _u(obj.get('signature')), 'doc': _u(obj.get('doc')),
                        'representation': _u(obj.get('repr_text')),
                        'attributes': obj.get('attributes') or {},
                        'evidence': _u(obj.get('evidence_type') or 'RUNTIME_INTROSPECTION'),
                        'verification_status': _u(obj.get('verification_status') or 'INSPECTED'),
                        'source': {'type': 'live_repl', 'module': name,
                                   'path': _u(item.get('path'))}})
            data['symbols'] = [row for row in data.get('symbols', [])
                               if not is_forbidden_bigworld_target(
                                   row.get('qualified_name') or row.get('name'))]
            if name == 'runtime.modules':
                # This record is a point-in-time sys.modules inventory, not a
                # cumulative API catalogue. Replace it so unloaded/filtered
                # modules (including old mods/res_mods entries) disappear.
                data['symbols'] = symbols
            else:
                data['symbols'] = self._merge(data.get('symbols', []), symbols, 'qualified_name')
            if dictionaries is not None:
                for symbol in symbols:
                    attrs = symbol.get('attributes') or {}
                    value_type = attrs.get('value_type')
                    if value_type:
                        try:
                            observed_value = None
                            value_text = _u(symbol.get('representation', '')).strip()
                            type_lower = _u(value_type).lower()
                            if type_lower.endswith(('.int', '.long', 'int', 'long')):
                                try:
                                    observed_value = int(value_text, 0)
                                except Exception:
                                    pass
                            elif type_lower.endswith(('.float', 'float')):
                                try:
                                    observed_value = float(value_text)
                                except Exception:
                                    pass
                            dictionaries.observe_type(value_type,
                                value=observed_value,
                                source='runtime_module:' + name,
                                path=symbol.get('qualified_name', ''))
                        except Exception:
                            pass
                    elif _u(symbol.get('kind')).lower() in ('unknown', 'runtime_object'):
                        try:
                            dictionaries.observe_unknown('runtime_symbol',
                                symbol.get('qualified_name') or symbol.get('name'),
                                evidence=symbol.get('representation', ''),
                                path=symbol.get('qualified_name', ''))
                        except Exception:
                            pass
            unknowns = data.setdefault('unknowns', [])
            tasks = data.setdefault('follow_up_tasks', [])
            for obj in item.get('objects', []):
                if not isinstance(obj, dict):
                    continue
                kind = _u(obj.get('kind', 'unknown')).lower()
                qname = _u(obj.get('qualified_name') or obj.get('name')).strip()
                if is_forbidden_bigworld_target(qname):
                    continue
                if qname and kind in ('unknown', 'runtime_object'):
                    if qname not in unknowns:
                        unknowns.append(qname)
                    task_id = 'inspect-unknown-' + _hash(qname)[:16]
                    if not any(task.get('id') == task_id for task in tasks if isinstance(task, dict)):
                        tasks.append({'id': task_id,
                            'title': 'Safely inspect unknown runtime object ' + qname,
                            'method': 'Read-only metadata and descriptor inspection; do not invoke it',
                            'risk': 'low', 'status': 'pending'})
                elif qname:
                    task_id = 'inspect-unknown-' + _hash(qname)[:16]
                    for task in tasks:
                        if isinstance(task, dict) and task.get('id') == task_id:
                            task['status'] = 'completed'
                    if qname in unknowns:
                        unknowns.remove(qname)
            rels = []
            for rel in item.get('relationships', []):
                if isinstance(rel, dict):
                    if (is_forbidden_bigworld_target(rel.get('source_name')) or
                            is_forbidden_bigworld_target(rel.get('target_name'))):
                        continue
                    rel = dict(rel)
                    rel['id'] = '|'.join([_u(rel.get('source_name')),
                        _u(rel.get('relation_type')), _u(rel.get('target_name'))])
                    rels.append(rel)
            data['dependencies'] = [
                row for row in data.get('dependencies', [])
                if not (is_forbidden_bigworld_target(row.get('source_name')) or
                        is_forbidden_bigworld_target(row.get('target_name')))]
            if name == 'runtime.modules':
                data['dependencies'] = rels
            else:
                data['dependencies'] = self._merge(data.get('dependencies', []), rels, 'id')
            data['unknowns'] = [
                value for value in data.get('unknowns', [])
                if not is_forbidden_bigworld_target(value)]
            data['follow_up_tasks'] = [
                task for task in data.get('follow_up_tasks', [])
                if not (isinstance(task, dict) and
                        (is_forbidden_bigworld_target(task.get('title')) or
                         is_forbidden_bigworld_target(task.get('id'))))]
            stamp = _now()
            digest = _hash(self._dump({'symbols': symbols, 'relationships': rels}))
            evidence = data.setdefault('evidence', [])
            if not any(row.get('id') == digest for row in evidence if isinstance(row, dict)):
                evidence.append({'id': digest, 'timestamp_utc': stamp,
                    'classification': 'runtime_introspection',
                    'verification_status': 'INSPECTED',
                    'summary': 'Read-only REPL inventory: %d symbols and %d relationships%s.' % (
                        len(symbols), len(rels), ', truncated' if item.get('truncated') else ''),
                    'source': {'type': 'live_repl', 'path': _u(item.get('path'))}})
            if name in ('BigWorld', 'ResMgr') and not item.get('truncated') and symbols:
                completed_ids = ('bigworld-introspection-001', 'resmgr-introspection-001')
                for task in data.get('follow_up_tasks', []):
                    if isinstance(task, dict) and task.get('id') in completed_ids:
                        task['status'] = 'completed'
            if item.get('truncated'):
                data['status'] = 'needs_review'
                task_id = 'review-truncated-' + digest[:16]
                tasks = data.setdefault('follow_up_tasks', [])
                if not any(task.get('id') == task_id for task in tasks if isinstance(task, dict)):
                    tasks.append({'id': task_id, 'title': 'Inspect remaining members of ' + name,
                        'method': 'Repeat read-only REPL inspection in smaller batches',
                        'risk': 'low', 'status': 'pending'})
            else:
                data['status'] = 'runtime_inspected'
                for task in tasks:
                    if isinstance(task, dict) and task.get('title') == 'Inspect remaining members of ' + name:
                        task['status'] = 'completed'
            data['last_researched_utc'] = stamp
            data['summary'] = 'Merged %d runtime symbols and %d relationships.' % (
                len(data.get('symbols', [])), len(data.get('dependencies', [])))
            saved_path = self._save(name, data, update_index)
            if self.taxonomy is not None:
                try:
                    artifact = os.path.relpath(jp, self.root).replace('\\', '/')
                    self.taxonomy.register_module(name, item, artifact)
                except Exception:
                    pass
            if self.research_graph is not None:
                try:
                    graph = self.research_graph
                    if name == 'runtime.modules':
                        if not item.get('truncated'):
                            graph.supersede_outgoing(
                                'runtime.sys.modules', ['CONTAINS'])
                        for symbol in symbols:
                            qname = _u(symbol.get('qualified_name'))
                            prefix = 'runtime.modules.'
                            if not qname.startswith(prefix):
                                continue
                            module_name = qname[len(prefix):]
                            if not module_name:
                                continue
                            module_id = 'runtime.module:' + module_name
                            graph.add_node(
                                module_id, module_name, 'runtime_module',
                                'runtime', 'DISCOVERED',
                                {'module_path': _u((symbol.get('attributes') or {}).get('module_path')),
                                 'inventory': 'sys.modules'},
                                'Observed in sys.modules during live REPL inventory.')
                            graph.add_edge(
                                'runtime.sys.modules', module_id, 'CONTAINS',
                                'sys.modules inventory returned this loaded module.',
                                source='live_REPL')
                    else:
                        module_id = 'runtime.module:' + name
                        if not item.get('truncated'):
                            graph.supersede_outgoing(module_id)
                            graph.supersede_outgoing_prefix(
                                'runtime.symbol:' + name + '.')
                        graph.add_node(
                            module_id, name, 'runtime_module', 'runtime',
                            'PARTIAL' if item.get('truncated') else 'INSPECTED',
                            {'path': _u(item.get('path'))},
                            'Module namespace inspected through read-only REPL.')
                        graph.add_edge(
                            'root:runtime', module_id, 'CONTAINS',
                            'sys.modules inventory returned this loaded module.',
                            source='live_REPL')
                        for symbol in symbols:
                            qname = _u(symbol.get('qualified_name')).strip()
                            if not qname:
                                continue
                            symbol_id = 'runtime.symbol:' + qname
                            graph.add_node(
                                symbol_id, qname, _u(symbol.get('kind') or 'unknown'),
                                'runtime',
                                _u(symbol.get('verification_status') or 'INSPECTED'),
                                {'module': name,
                                 'signature': _u(symbol.get('signature')),
                                 'doc': _u(symbol.get('doc'))[:4000]},
                                'Member enumerated from an inspected module namespace.')
                            graph.add_edge(
                                module_id, symbol_id, 'EXPOSES',
                                'Member enumerated from module namespace.',
                                source='live_REPL')
                        relation_map = {
                            'DECLARES_PROPERTY': 'DECLARES',
                            'EXPOSES_RUNTIME_INSTANCE': 'EXPOSES',
                            'LOADED_MODULE': 'CONTAINS'
                        }
                        for rel in rels:
                            relation = _u(rel.get('relation_type')).upper().strip()
                            relation = relation_map.get(relation, relation)
                            if relation not in (
                                    'IMPORTS', 'INHERITS', 'REFERENCES',
                                    'EXPOSES', 'CREATES', 'CALLS',
                                    'SUBSCRIBES', 'LOADS', 'IMPLEMENTS',
                                    'DECLARES', 'USES', 'RETURNS',
                                    'HAS_PROPERTY', 'INSTANCE_OF'):
                                continue
                            source_name = _u(rel.get('source_name')).strip()
                            target_name = _u(rel.get('target_name')).strip()
                            if not source_name or not target_name:
                                continue
                            source_id = module_id if source_name == name else 'runtime.symbol:' + source_name
                            target_id = ('runtime.module:' + target_name
                                         if relation == 'CONTAINS'
                                         else 'runtime.symbol:' + target_name)
                            graph.add_edge(
                                source_id, target_id, relation,
                                _u(rel.get('evidence') or
                                   'Relationship emitted by runtime introspection.'),
                                source='live_REPL', status='OBSERVED')
                    self._graph_dirty = True
                except Exception:
                    pass
            return saved_path

    def save_loaded_modules(self, modules, truncated=False):
        item = {'module': 'runtime.modules', 'path': 'sys.modules',
                'objects': [], 'relationships': [], 'truncated': bool(truncated)}
        for module in modules or []:
            name = _u(module.get('name')).strip()
            if name:
                item['objects'].append({'qualified_name': 'runtime.modules.' + name,
                    'name': name, 'kind': 'loaded_module', 'module': 'runtime.modules',
                    'doc': 'Module present in sys.modules during the REPL inventory.',
                    'repr_text': _u(module.get('path')),
                    'attributes': {'module_path': _u(module.get('path')),
                                   'game_module': bool(module.get('game'))},
                    'status': 'DISCOVERED', 'verification_status': 'DISCOVERED',
                    'evidence_type': 'RUNTIME_MODULE_INVENTORY'})
        return self.save_runtime_module(item)


    def save_runtime_environment(self, environment):
        """Persist read-only Python/OS runtime metadata without environment values."""
        environment = dict(environment or {})
        with self.lock:
            name = 'RuntimeEnvironment'
            folder, jp, mp = self._paths(name)
            data = self._read(jp, self._default(name))
            environment_id = _hash(json.dumps(
                environment, ensure_ascii=True, sort_keys=True))
            summary = ('Python %s on %s; executable=%s; loaded_modules=%s.' %
                (_u(environment.get('python_version')).splitlines()[0][:200],
                 _u(environment.get('platform')),
                 _u(environment.get('executable')),
                 _u(environment.get('loaded_module_count'))))
            row = {
                'id': environment_id,
                'claim': summary,
                'runtime_environment': environment,
                'source': {'type': 'read_only_repl_runtime_inventory'}
            }
            data['findings'] = self._merge(
                data.get('findings', []), [row], 'id')
            data['title'] = 'WoT client Python and process runtime baseline'
            data['status'] = 'inspected'
            data['last_researched_utc'] = _now()
            data['summary'] = summary
            saved_path = self._save(name, data)
            if self.taxonomy is not None:
                try:
                    artifact = os.path.relpath(jp, self.root).replace('\\', '/')
                    self.taxonomy.register('00_runtime_environment',
                        '01_python_runtime', {
                            'id': 'runtime-environment:' + environment_id,
                            'kind': 'python_runtime_environment',
                            'python_version': _u(environment.get('python_version')).splitlines()[0][:200],
                            'platform': _u(environment.get('platform')),
                            'executable': _u(environment.get('executable')),
                            'artifact': artifact})
                    self.taxonomy.register('00_runtime_environment',
                        '02_client_build', {
                            'id': 'client-platform:' + environment_id,
                            'kind': 'client_platform_baseline',
                            'os_name': _u(environment.get('os_name')),
                            'machine': _u(environment.get('machine')),
                            'architecture': _u(environment.get('architecture')),
                            'artifact': artifact})
                    self.taxonomy.register('00_runtime_environment',
                        '03_loaded_modules', {
                            'id': 'loaded-modules:' + environment_id,
                            'kind': 'loaded_module_inventory_summary',
                            'count': int(environment.get('loaded_module_count', 0)),
                            'builtin_count': len(environment.get('builtin_module_names', [])),
                            'artifact': artifact})
                    self.taxonomy.register('00_runtime_environment',
                        '04_paths_configuration', {
                            'id': 'runtime-paths:' + environment_id,
                            'kind': 'runtime_search_paths',
                            'path_count': len(environment.get('sys_path', [])),
                            'artifact': artifact})
                    self.taxonomy.register('00_runtime_environment',
                        '05_process_environment', {
                            'id': 'environment-names:' + environment_id,
                            'kind': 'environment_variable_name_inventory',
                            'variable_count': len(environment.get('environment_variable_names', [])),
                            'values_collected': False,
                            'artifact': artifact})
                except Exception:
                    pass
            if self.research_graph is not None:
                try:
                    graph = self.research_graph
                    process_id = 'runtime.process'
                    python_id = 'runtime.python'
                    modules_id = 'runtime.sys.modules'
                    executable = _u(environment.get('executable'))
                    graph.add_node(
                        process_id, 'WoT client process context',
                        'process_context', 'live_REPL', 'INSPECTED',
                        {'pid': environment.get('process_id'),
                         'executable_reported_by_sys_executable': executable,
                         'working_directory': _u(environment.get('current_working_directory')),
                         'os_name': _u(environment.get('os_name')),
                         'platform': _u(environment.get('platform'))},
                        'Process context observed from embedded Python; executable path is sys.executable, not an independently queried OS process image.')
                    graph.add_edge(
                        'root:runtime', process_id, 'CONTAINS',
                        'The embedded Python runtime reported this process context.',
                        source='live_REPL', status='OBSERVED')
                    graph.add_node(
                        python_id, 'Embedded Python runtime',
                        'python_runtime', 'live_REPL', 'INSPECTED',
                        {'version': _u(environment.get('python_version')),
                         'prefix': _u(environment.get('prefix')),
                         'exec_prefix': _u(environment.get('exec_prefix')),
                         'byteorder': _u(environment.get('byteorder')),
                         'default_encoding': _u(environment.get('default_encoding'))},
                        'Runtime metadata returned by sys and platform.')
                    graph.add_edge(
                        process_id, python_id, 'CONTAINS',
                        'The process context exposes this embedded Python runtime.',
                        source='live_REPL', status='OBSERVED')
                    graph.add_node(
                        modules_id, 'sys.modules',
                        'loaded_module_registry', 'live_REPL', 'INSPECTED',
                        {'module_count': int(environment.get('loaded_module_count', 0) or 0),
                         'inventory_source': 'sys.modules'},
                        'Loaded module registry enumerated from the live embedded Python runtime.')
                    graph.add_edge(
                        python_id, modules_id, 'CONTAINS',
                        'The embedded Python runtime exposes sys.modules.',
                        source='live_REPL', status='OBSERVED')
                    self._graph_dirty = True
                except Exception:
                    pass
            return saved_path


    def save_network_contract(self, source_path, analysis, source_artifact='',
                              source_sha256=''):
        """Store parsed .def/entities.xml evidence once per logical source path."""
        source_path = _u(source_path).replace('\\', '/').strip()
        analysis = dict(analysis or {})
        contract_type = _u(analysis.get('contract_type') or 'unknown_contract')
        if not source_path:
            return None
        if contract_type == 'entity_registry':
            topic_id = '06_entities_xml'
            domain_id = '04_network_contracts'
            label = 'Entity registry'
        else:
            topic_id = '01_entity_definitions'
            domain_id = '04_network_contracts'
            label = 'Entity definition'
        with self.lock:
            name = 'NetworkContracts'
            folder, jp, mp = self._paths(name)
            data = self._read(jp, self._default(name))
            contract_id = _hash(source_path.lower() + '|' + _u(source_sha256))
            counts = analysis.get('counts', {})
            if not isinstance(counts, dict):
                counts = {}
            entity_name = _u(analysis.get('entity_name') or '')
            summary = ('%s %s: %d properties, %d interfaces, %d client/cell/base methods.' %
                (label, entity_name or source_path,
                 int(counts.get('properties', 0)),
                 int(counts.get('interfaces', 0)),
                 int(counts.get('client_methods', 0)) +
                 int(counts.get('cell_methods', 0)) +
                 int(counts.get('base_methods', 0))))
            if contract_type == 'entity_registry':
                summary = ('Entity registry %s: %d entries across %d tags.' %
                    (source_path, int(counts.get('entries', 0)),
                     int(counts.get('tags', 0))))
            row = {
                'id': contract_id,
                'claim': summary,
                'contract_type': contract_type,
                'entity_name': entity_name,
                'source_path': source_path,
                'source_artifact': _u(source_artifact),
                'source_sha256': _u(source_sha256),
                'parse_status': _u(analysis.get('parse_status') or 'unknown'),
                'contract_analysis': analysis
            }
            data['findings'] = self._merge(
                data.get('findings', []), [row], 'id')
            data['title'] = 'WoT entity definitions and network contracts'
            data['status'] = ('inspected' if analysis.get('parse_status') == 'parsed'
                              else 'needs_review')
            data['last_researched_utc'] = _now()
            data['summary'] = 'Structured .def and entities.xml declarations, preserving exact field names and values.'
            evidence = data.setdefault('evidence', [])
            evidence_id = _hash(source_path + '|' + _u(source_sha256))
            if not any(item.get('id') == evidence_id for item in evidence
                       if isinstance(item, dict)):
                evidence.append({
                    'id': evidence_id,
                    'timestamp_utc': _now(),
                    'classification': 'parsed_entity_contract' if
                        analysis.get('parse_status') == 'parsed' else 'unparsed_entity_contract',
                    'summary': summary,
                    'source': {'type': 'local_read_only_resource_copy',
                               'path': source_path,
                               'artifact': _u(source_artifact)}
                })
            saved_path = self._save(name, data)
            if self.taxonomy is not None:
                try:
                    artifact = os.path.relpath(jp, self.root).replace('\\', '/')
                    self.taxonomy.register(domain_id, topic_id, {
                        'id': 'network-contract:' + contract_id,
                        'kind': contract_type,
                        'entity_name': entity_name,
                        'source_path': source_path,
                        'artifact': artifact,
                        'source_artifact': _u(source_artifact),
                        'parse_status': _u(analysis.get('parse_status') or 'unknown'),
                        'counts': counts})
                    if analysis.get('parse_status') != 'parsed':
                        self.taxonomy.register_unknown(
                            'entity_contract_parse', source_path, artifact,
                            '; '.join(analysis.get('warnings', []) or []))
                except Exception:
                    pass
            if self.research_graph is not None:
                try:
                    contract_id = 'contract:' + source_path + '|' + contract_id
                    verification = _u(analysis.get('parse_status') or 'UNKNOWN')
                    graph = self.research_graph
                    graph.add_node(
                        contract_id, entity_name or source_path,
                        'network_contract', 'contracts', verification,
                        {'contract_type': contract_type,
                         'source_path': source_path,
                         'source_sha256': _u(source_sha256),
                         'counts': counts},
                        'Parsed or attempted .def/entities.xml contract from project resource pipeline.')
                    graph.add_edge(
                        'root:contracts', contract_id, 'CONTAINS',
                        'Network contract record saved for ' + source_path,
                        source='resource_pipeline', status=verification)
                    self._graph_dirty = True
                except Exception:
                    pass
            return saved_path


    def save_signature_probe(self, item):
        """Persist a bounded TypeError signature candidate from the reviewed probe allowlist."""
        item = dict(item or {})
        target = _u(item.get('target')).strip()
        if not target:
            return None
        with self.lock:
            name = 'NativeSignatures'
            folder, jp, mp = self._paths(name)
            data = self._read(jp, self._default(name))
            classification = _u(item.get('classification') or 'UNKNOWN')
            message = _u(item.get('raw_message') or item.get('note') or '')
            probe_id = _hash(target + '|' + classification + '|' + message)
            finding = {
                'id': probe_id,
                'claim': ('Native signature evidence for %s: %s' %
                          (target, classification)),
                'classification': 'native_signature_candidate',
                'verification_status': _u(item.get('verification_status') or 'UNKNOWN'),
                'signature_probe': item,
                'source': {
                    'type': 'reviewed_read_only_typeerror_probe',
                    'target': target,
                    'probe_policy': _u(item.get('probe_policy'))
                }
            }
            data['findings'] = self._merge(
                data.get('findings', []), [finding], 'id')
            evidence = data.setdefault('evidence', [])
            if not any(row.get('id') == probe_id for row in evidence
                       if isinstance(row, dict)):
                evidence.append({
                    'id': probe_id,
                    'timestamp_utc': _now(),
                    'classification': 'native_signature_candidate',
                    'summary': '%s: %s' % (target, classification),
                    'source': {'type': 'reviewed_read_only_typeerror_probe',
                               'target': target}
                })
            data['title'] = 'Native API signature evidence'
            data['status'] = ('needs_review' if
                item.get('verification_status') in ('SIGNATURE_CANDIDATE', 'UNKNOWN')
                else 'inspected')
            data['last_researched_utc'] = _now()
            data['summary'] = 'Bounded signature metadata and read-only TypeError probe observations.'
            saved_path = self._save(name, data)
            if self.taxonomy is not None:
                try:
                    artifact = os.path.relpath(jp, self.root).replace('\\', '/')
                    self.taxonomy.register(
                        '01_cpp_core', '09_native_signatures',
                        {'id': 'native-signature:' + _hash(target),
                         'kind': 'native_signature_probe',
                         'target': target,
                         'classification': classification,
                         'verification_status': _u(item.get('verification_status') or 'UNKNOWN'),
                         'artifact': artifact})
                    if item.get('verification_status') == 'UNKNOWN':
                        self.taxonomy.register_unknown(
                            'native_signature_probe', target, artifact,
                            classification)
                except Exception:
                    pass
            if self.research_graph is not None:
                try:
                    target_id = 'api.symbol:' + target
                    verification = _u(item.get('verification_status') or 'UNKNOWN')
                    graph = self.research_graph
                    graph.add_node(
                        target_id, target, 'native_api_callable', 'api',
                        verification,
                        {'classification': classification,
                         'signature_candidates': item.get('signature_candidates', []),
                         'doc': _u(item.get('doc'))[:4000],
                         'raw_message': message[:4000]},
                        'Native callable documentation or reviewed TypeError probe result.')
                    graph.add_edge(
                        'root:api', target_id, 'CONTAINS',
                        'API signature evidence was persisted from a reviewed probe.',
                        source='signature_probe', status=verification)
                    graph.add_edge(
                        target_id, 'runtime.symbol:' + target, 'DESCRIBES',
                        'Reviewed signature probe resolved this exact attribute from an already-loaded module namespace.',
                        source='signature_probe', status='OBSERVED')
                    self._graph_dirty = True
                except Exception:
                    pass
            return saved_path


    def save_error_record(self, category, target, error):
        """Append diagnostics without hydrating an unbounded error collection.

        ResearchErrors.json used to be read and merged for every failure. Once
        that record grew large, reporting the original exception could itself
        raise MemoryError and hide the real failure. Append-only bounded JSONL
        shards keep diagnostics durable and cheap to write.
        """
        with self.lock:
            directory = os.path.join(self.root, '_system', 'diagnostics')
            if not os.path.isdir(directory):
                os.makedirs(directory)
            names = sorted(
                name for name in os.listdir(directory)
                if name.startswith('research_errors.') and
                name.endswith('.jsonl'))
            shard_name = names[-1] if names else 'research_errors.0001.jsonl'
            shard_path = os.path.join(directory, shard_name)
            if os.path.isfile(shard_path) and (
                    os.path.getsize(shard_path) >= MAX_DIAGNOSTIC_SHARD_BYTES):
                try:
                    shard_number = int(shard_name.split('.')[1]) + 1
                except Exception:
                    shard_number = len(names) + 1
                shard_name = 'research_errors.%04d.jsonl' % shard_number
                shard_path = os.path.join(directory, shard_name)
            stamp = _now()
            detail = _u(error)[-6000:]
            record_id = _hash(_u(category) + '|' + _u(target) + '|' + detail)
            row = {
                'id': record_id,
                'timestamp_utc': stamp,
                'category': _u(category),
                'target': _u(target),
                'error': detail,
                'classification': 'runtime_error',
                'source': 'browser_diagnostic'
            }
            payload = _u(json.dumps(
                row, ensure_ascii=True, sort_keys=True,
                separators=(',', ':'))).encode('utf-8') + b'\n'
            with open(shard_path, 'ab') as stream:
                stream.write(payload)
                stream.flush()
            if self.taxonomy is not None:
                try:
                    artifact = os.path.relpath(
                        shard_path, self.root).replace('\\', '/')
                    self.taxonomy.register_unknown(
                        category, target, artifact, detail[-1200:])
                except Exception:
                    pass
            if self.research_graph is not None:
                try:
                    graph = self.research_graph
                    category_text = _u(category).strip()
                    target_text = _u(target).strip()
                    error_text = detail[:4000]
                    category_upper = category_text.upper()
                    if 'VFS' in category_upper:
                        root_id = 'root:vfs'
                        target_id = 'vfs.path:' + target_text.replace('\\', '/').strip('/')
                    elif 'STATIC' in category_upper:
                        root_id = 'root:static'
                        target_id = 'static.source:' + target_text.replace('\\', '/').strip('/')
                    elif 'RESOURCE' in category_upper:
                        root_id = 'root:resources'
                        target_id = 'resource.artifact:' + target_text
                    elif 'CONTRACT' in category_upper or 'ENTITY' in category_upper:
                        root_id = 'root:contracts'
                        target_id = ''
                    elif 'SIGNATURE' in category_upper or 'API' in category_upper:
                        root_id = 'root:api'
                        target_id = 'api.symbol:' + target_text
                    else:
                        root_id = 'root:runtime'
                        target_id = 'runtime.module:' + target_text
                    error_id = 'error:%s:%s:%s' % (
                        category_text, target_text, _hash(error_text))
                    graph.add_node(
                        error_id, category_text + ': ' + target_text,
                        'research_error', 'errors', 'ERROR',
                        {'category': category_text, 'target': target_text,
                         'message': error_text},
                        'Error captured by the scanner; it does not establish API absence.')
                    graph.add_edge(
                        root_id, error_id, 'CONTAINS',
                        'Scanner error record: %s / %s.' % (
                            category_text, target_text),
                        source='scanner', status='ERROR')
                    if target_id and graph.node_id(target_id) in graph.nodes:
                        graph.add_edge(
                            target_id, error_id, 'HAS_ERROR',
                            'Scanner error was associated with this discovered target.',
                            source='scanner', status='ERROR')
                    self._graph_dirty = True
                except Exception:
                    pass
            return os.path.relpath(shard_path, self.root).replace('\\', '/')

    def save_resource_artifact(self, topic, record, update_index=True):
        """Index one decoded local resource while keeping its payload in wotdata/resources."""
        topic = _u(topic).strip()
        if not topic:
            raise ValueError('Resource topic is required')
        with self.lock:
            data = self._read(self._paths(topic)[1], self._default(topic))
            row = dict(record or {})
            resource_path = _u(row.get('path')).strip()
            if not resource_path:
                raise ValueError('Resource path is required')
            row['id'] = _u(row.get('id') or _hash(resource_path))
            data['resources'] = self._merge(
                data.get('resources', []), [row], 'id')
            data['title'] = 'Decoded game resources: ' + topic
            data['status'] = 'resource_inspected'
            data['last_researched_utc'] = _now()
            data['summary'] = 'Indexed %d decoded or inspected client resources.' % len(data['resources'])
            evidence_id = _hash(self._dump(row))
            evidence = data.setdefault('evidence', [])
            if not any(item.get('id') == evidence_id for item in evidence
                       if isinstance(item, dict)):
                evidence.append({
                    'id': evidence_id,
                    'timestamp_utc': _now(),
                    'classification': 'confirmed_resource_decode',
                    'summary': _u(row.get('summary') or 'Resource decoded and saved.'),
                    'source': {
                        'type': 'local_read_only_copy',
                        'path': resource_path,
                        'package_path': _u(row.get('package_path'))
                    }
                })
            saved_path = self._save(topic, data, update_index)
            if self.taxonomy is not None:
                try:
                    artifact = os.path.relpath(self._paths(topic)[1], self.root).replace('\\', '/')
                    self.taxonomy.register_resource(
                        resource_path, row.get('extension') or os.path.splitext(resource_path)[1],
                        artifact, row.get('status') or 'inspected',
                        row.get('summary') or '')
                except Exception:
                    pass
            if (self.research_graph is not None and
                    not is_excluded_vfs_path(resource_path)):
                try:
                    graph = self.research_graph
                    artifact_id = 'resource.artifact:' + resource_path
                    verification = _u(row.get('status') or 'INSPECTED')
                    graph.add_node(
                        artifact_id, resource_path, 'decoded_resource',
                        'resources', verification,
                        {'topic': topic,
                         'extension': _u(row.get('extension') or
                                         os.path.splitext(resource_path)[1]),
                         'artifact_path': _u(row.get('artifact_path') or
                                             row.get('json_artifact') or ''),
                         'summary': _u(row.get('summary'))[:1500]},
                        'Resource Pipeline saved a decoded or inspected artifact.')
                    graph.add_edge(
                        'root:resources', artifact_id, 'CONTAINS',
                        'Decoded resource artifact was saved by Resource Pipeline.',
                        source='resource_pipeline', status=verification)
                    graph.add_edge(
                        'vfs.path:' + resource_path, artifact_id, 'DECODES',
                        'Resource Pipeline produced this artifact from the selected VFS resource.',
                        source_kind='vfs_file', target_kind='decoded_resource',
                        source='resource_pipeline', status=verification)
                    self._graph_dirty = True
                except Exception:
                    pass
            return saved_path

    def save_resource_batch(self, directory, entries, sections=None, error='', update_index=True):
        if is_excluded_vfs_path(directory):
            return None
        name = 'ResMgr'
        with self.lock:
            folder, jp, mp = self._paths(name)
            data = self._read(jp, self._default(name), hydrate_jsonl=False)
            incoming = []
            for entry in entries or []:
                if isinstance(entry, dict):
                    path = _u(entry.get('path') or entry.get('name')).strip()
                    if path and not is_excluded_vfs_path(path):
                        extension = _u(entry.get('extension')).lower()
                        row = {'id': path, 'path': path,
                            'name': _u(entry.get('name')), 'kind': _u(entry.get('kind', 'unknown')),
                            'extension': extension,
                            'source': 'ResMgr.readDirectory', 'evidence': 'DISCOVERED_RUNTIME'}
                        # A VFS path is a candidate, not proof of importability.
                        if extension in ('.py', '.pyc', '.pyd', '.dll', '.so', '.dylib'):
                            row['module_candidate'] = True
                            row['module_candidate_status'] = 'DISCOVERED_PATH_ONLY'
                            row['module_candidate_type'] = (
                                'python_source' if extension == '.py' else
                                'python_bytecode' if extension == '.pyc' else
                                'native_or_extension_binary')
                        incoming.append(row)
            # Keep VFS resources in immutable per-directory JSONL shards.
            # Re-scanning a directory replaces only that directory's shard;
            # it never loads or rewrites every previously discovered path.
            resource_shards = data.setdefault('jsonl_shards', {})
            resource_counts = data.setdefault('collection_counts', {})
            resource_shard_names = list(resource_shards.get('resources', []) or [])
            legacy_resources = [
                row for row in data.get('resources', [])
                if isinstance(row, dict) and
                not is_excluded_vfs_path(row.get('path') or row.get('id'))]
            if legacy_resources:
                legacy_name = 'ResMgr.resources.legacy.%s.jsonl' % _hash(
                    self._dump(legacy_resources))[:16]
                legacy_payload = b''.join(
                    _u(json.dumps(row, ensure_ascii=False, sort_keys=True,
                                  separators=(',', ':'))).encode('utf-8') + b'\n'
                    for row in legacy_resources)
                if len(legacy_payload) > self.limit:
                    raise ValueError('Legacy VFS resource migration exceeds the per-file size limit')
                self._atomic(os.path.join(folder, legacy_name), legacy_payload)
                if legacy_name not in resource_shard_names:
                    resource_shard_names.append(legacy_name)
                resource_counts['resources'] = (
                    int(resource_counts.get('resources', 0) or 0) +
                    len(legacy_resources))
            data['resources'] = []
            directory_key = _hash(_u(directory).replace('\\', '/').strip('/'))[:20]
            directory_counts = data.setdefault('vfs_directory_counts', {})
            previous_count = int(directory_counts.get(directory_key, 0) or 0)
            old_prefix = 'ResMgr.vfs.%s.' % directory_key
            old_directory_shards = []
            if not error:
                old_directory_shards = [
                    shard_name for shard_name in resource_shard_names
                    if _u(shard_name).startswith(old_prefix)]
                resource_shard_names = [
                    shard_name for shard_name in resource_shard_names
                    if shard_name not in old_directory_shards]
            generation = _hash(_now() + directory_key + self._dump(incoming))[:10]
            new_directory_shards = []
            chunk = []
            chunk_bytes = 0
            part = 1
            rows_to_write = [] if error else incoming
            for row in rows_to_write:
                line = _u(json.dumps(row, ensure_ascii=False, sort_keys=True,
                                     separators=(',', ':'))).encode('utf-8') + b'\n'
                if len(line) > self.limit:
                    raise ValueError('Single VFS resource row exceeds the per-file size limit')
                if chunk and chunk_bytes + len(line) > self.limit:
                    shard_name = '%s%s.%s.%04d.jsonl' % (
                        old_prefix, generation, 'resources', part)
                    self._atomic(os.path.join(folder, shard_name), b''.join(chunk))
                    new_directory_shards.append(shard_name)
                    part += 1
                    chunk, chunk_bytes = [], 0
                chunk.append(line)
                chunk_bytes += len(line)
            if chunk:
                shard_name = '%s%s.%s.%04d.jsonl' % (
                    old_prefix, generation, 'resources', part)
                self._atomic(os.path.join(folder, shard_name), b''.join(chunk))
                new_directory_shards.append(shard_name)
            resource_shard_names.extend(new_directory_shards)
            resource_shards['resources'] = resource_shard_names
            if not error:
                directory_counts[directory_key] = len(incoming)
            replacement_count = previous_count if error else len(incoming)
            resource_total = max(
                0, int(resource_counts.get('resources', 0) or 0) -
                previous_count + replacement_count)
            resource_counts['resources'] = resource_total
            resource_cap_reached = bool(
                MAX_RESOURCE_RECORDS and resource_total > MAX_RESOURCE_RECORDS)
            if resource_cap_reached:
                # Never silently truncate a VFS directory snapshot.
                raise ValueError(
                    'VFS resource inventory exceeds the configured record cap; '
                    'increase capacity or partition the inventory before scanning.')
            stamp = _now()
            pending_tasks = data.setdefault('follow_up_tasks', [])
            unresolved = []
            sections = [section for section in (sections or [])
                        if isinstance(section, dict) and
                        not is_excluded_vfs_path(section.get('path'))]
            for section in sections:
                if isinstance(section, dict) and section.get('error'):
                    section_path = _u(section.get('path') or directory)
                    unresolved.append(section_path)
                    task_id = 'retry-section-' + _hash(section_path)[:16]
                    if not any(task.get('id') == task_id for task in pending_tasks if isinstance(task, dict)):
                        pending_tasks.append({'id': task_id,
                            'title': 'Retry read-only DataSection inspection: ' + section_path,
                            'method': 'Reopen the resource and inspect in bounded batches',
                            'risk': 'low', 'status': 'pending'})
            if resource_cap_reached:
                cap_task_id = 'resource-cap-' + _hash('ResMgr')[:16]
                if not any(task.get('id') == cap_task_id for task in pending_tasks if isinstance(task, dict)):
                    pending_tasks.append({'id': cap_task_id,
                        'title': 'Review ResMgr inventory capacity and split large resource namespaces',
                        'method': 'Research selected VFS roots in smaller logical groups; do not increase the 99 MB file limit',
                        'risk': 'low', 'status': 'pending'})
                cap_note = 'Resource inventory reached the safe %d-record cap; additional paths require partitioned storage.' % MAX_RESOURCE_RECORDS
                if cap_note not in data.setdefault('unknowns', []):
                    data['unknowns'].append(cap_note)
            if error:
                task_id = 'retry-vfs-' + _hash(directory)[:16]
                if not any(task.get('id') == task_id for task in pending_tasks if isinstance(task, dict)):
                    pending_tasks.append({'id': task_id,
                        'title': 'Retry ResMgr directory inventory: ' + _u(directory),
                        'method': 'Repeat read-only ResMgr.readDirectory after checking the client connection',
                        'risk': 'low', 'status': 'pending'})
            unknown_list = data.setdefault('unknowns', [])
            for unknown_path in unresolved:
                note = 'DataSection inspection failed: ' + unknown_path
                if note not in unknown_list:
                    unknown_list.append(note)
            for section in sections or []:
                if isinstance(section, dict) and not section.get('error'):
                    section_path = _u(section.get('path') or directory)
                    note = 'DataSection inspection failed: ' + section_path
                    if note in unknown_list:
                        unknown_list.remove(note)
                    retry_id = 'retry-section-' + _hash(section_path)[:16]
                    for task in pending_tasks:
                        if isinstance(task, dict) and task.get('id') == retry_id:
                            task['status'] = 'completed'
            if not error:
                retry_id = 'retry-vfs-' + _hash(directory)[:16]
                for task in pending_tasks:
                    if isinstance(task, dict) and task.get('id') == retry_id:
                        task['status'] = 'completed'
            fid = 'vfs:' + _hash(directory)[:16]
            finding = {'id': fid,
                'claim': 'ResMgr.readDirectory inspected %s and returned %d entries; %d selected resources were opened as DataSections.' % (
                    _u(directory), len(incoming), len(sections or [])),
                'classification': 'confirmed_runtime',
                'source': {'type': 'live_repl', 'expression': 'ResMgr.readDirectory(%r)' % _u(directory)}}
            data['findings'] = self._merge(data.get('findings', []), [finding], 'id')
            section_findings = []
            for section in sections or []:
                if not isinstance(section, dict) or section.get('error'):
                    continue
                section_path = _u(section.get('path')).strip()
                nodes = section.get('nodes', [])
                if not section_path or not nodes:
                    continue
                samples = []
                for node in nodes[:30]:
                    if isinstance(node, dict):
                        samples.append({'path': _u(node.get('path')),
                                        'value': _u(node.get('value'))[:160]})
                section_findings.append({
                    'id': 'section:' + _hash(section_path)[:20],
                    'claim': 'Read-only DataSection inspection of %s returned %d scalar nodes; up to 30 concise samples are recorded.' % (
                        section_path, len(nodes)),
                    'classification': 'confirmed_runtime',
                    'samples': samples,
                    'source': {'type': 'ResMgr.openSection', 'path': section_path}
                })
            data['findings'] = self._merge(data.get('findings', []), section_findings, 'id')
            digest = _hash(self._dump({'directory': directory, 'entries': incoming,
                'sections': [{'path': row.get('path'), 'node_count': len(row.get('nodes', [])),
                              'error': row.get('error', '')} for row in (sections or [])]}))
            evidence = data.setdefault('evidence', [])
            if not any(row.get('id') == digest for row in evidence if isinstance(row, dict)):
                evidence.append({'id': digest, 'timestamp_utc': stamp,
                    'classification': 'confirmed_runtime',
                    'summary': 'VFS directory %s: %d entries, %d DataSection inspections%s.' % (
                        _u(directory), len(incoming), len(sections or []),
                        '; error: ' + _u(error)[:300] if error else ''),
                    'source': {'type': 'ResMgr.readDirectory', 'directory': _u(directory)}})
            data['status'] = 'partial' if (error or unresolved) else 'runtime_inspected'
            data['last_researched_utc'] = stamp
            data['summary'] = 'VFS inventory contains %d resource paths across per-directory JSONL shards.' % resource_total
            saved_path = self._save(name, data, update_index)
            if self.taxonomy is not None:
                try:
                    artifact = os.path.relpath(jp, self.root).replace('\\', '/')
                    self.taxonomy.register_vfs_batch(
                        directory, len(incoming), len(sections or []), artifact,
                        'partial' if (error or unresolved) else 'inspected', error)
                except Exception:
                    pass
            if self.research_graph is not None:
                try:
                    graph = self.research_graph
                    normalized_directory = _u(directory).replace('\\', '/').strip('/')
                    parent_id = ('vfs.path:' + normalized_directory
                                 if normalized_directory else 'root:vfs')
                    if not error:
                        graph.supersede_outgoing(
                            parent_id, ['CONTAINS'])
                    if normalized_directory:
                        graph.add_node(
                            parent_id, normalized_directory, 'vfs_directory',
                            'vfs', 'PARTIAL' if error else 'INSPECTED',
                            {'entry_count': len(incoming)},
                            'ResMgr.readDirectory(%r) completed.' % normalized_directory)
                    for entry in incoming:
                        path = _u(entry.get('path')).replace('\\', '/').strip('/')
                        if not path or is_excluded_vfs_path(path):
                            continue
                        kind = _u(entry.get('kind') or 'unknown').lower()
                        graph.add_node(
                            'vfs.path:' + path, path, 'vfs_' + kind,
                            'vfs', 'DISCOVERED_PATH_ONLY',
                            {'extension': _u(entry.get('extension'))},
                            'Path returned directly by ResMgr.readDirectory(%r).' % normalized_directory)
                        graph.add_edge(
                            parent_id, 'vfs.path:' + path, 'CONTAINS',
                            'ResMgr.readDirectory(%r) returned this immediate entry.' % normalized_directory,
                            source='live_REPL')
                    for section in sections or []:
                        if not isinstance(section, dict) or section.get('error'):
                            continue
                        section_path = _u(section.get('path')).replace('\\', '/').strip('/')
                        if section_path and not is_excluded_vfs_path(section_path):
                            graph.add_node(
                                'vfs.path:' + section_path, section_path,
                                'vfs_file', 'vfs', 'INSPECTED',
                                {'data_section_inspected': True,
                                 'scalar_node_count': len(section.get('nodes', []))},
                                'ResMgr.openSection succeeded for this selected path.')
                    self._graph_dirty = True
                except Exception:
                    pass
            return saved_path
