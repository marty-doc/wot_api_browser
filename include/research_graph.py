# -*- coding: utf-8 -*-
from __future__ import print_function
"""Evidence-backed relationship graph and breadth-first research layers (Python 2.7)."""
import datetime
import hashlib
import json
import os
import threading

MAX_FILE_BYTES = 99 * 1024 * 1024
SHARD_BYTES = 16 * 1024 * 1024
RELATION_TYPES = set((
    'CONTAINS', 'IMPORTS', 'INHERITS', 'REFERENCES', 'EXPOSES',
    'CREATES', 'CALLS', 'SUBSCRIBES', 'LOADS', 'IMPLEMENTS',
    'DECLARES', 'USES', 'RETURNS', 'HAS_PROPERTY', 'INSTANCE_OF',
    'DECLARES_PROPERTY', 'EXPOSES_RUNTIME_INSTANCE', 'LOADED_MODULE',
    'DECODES', 'DESCRIBES', 'SEARCHES', 'HAS_ERROR'
))

# A layer is not allowed to advance while any discovered sibling is still
# queued, being inspected, failed, or awaiting verification.
ACTIVE_NODE_STATUSES = set((
    'DISCOVERED', 'QUEUED', 'PENDING', 'INSPECTING', 'PARTIAL', 'ERROR',
    'FAILED', 'REFERENCED_NOT_VERIFIED', 'UNKNOWN_INCOMPLETE_INVENTORY',
    'DISCOVERED_PATH_ONLY', 'AMBIGUOUS_REFERENCE'
))
COVERAGE_GAP_STATUSES = set((
    'UNKNOWN', 'UNAVAILABLE', 'NOT_LOADED_AT_SCAN',
    'INTROSPECTION_UNSUPPORTED', 'UNSUPPORTED', 'BYTECODE_UNSUPPORTED',
    'PARSE_ERROR', 'DECODE_ERROR', 'UNSUPPORTED_FORMAT', 'ERROR', 'FAILED'
))


def _u(value):
    try:
        typ = unicode
    except NameError:
        typ = str
    if value is None:
        return u''
    if isinstance(value, typ):
        return value
    if isinstance(value, bytes):
        return value.decode('utf-8', 'replace')
    try:
        return typ(value)
    except Exception:
        return typ(repr(value))


def _hash(value):
    return hashlib.sha1(_u(value).encode('utf-8', 'replace')).hexdigest()


def _now():
    return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')


class ResearchGraph(object):
    """Append-only evidence graph; layers are rebuilt from observed directed edges."""

    def __init__(self, wotdata_root):
        self.root = os.path.join(os.path.abspath(wotdata_root), '_index', 'research_graph')
        self.layer_root = os.path.join(self.root, 'layers')
        if not os.path.isdir(self.layer_root):
            os.makedirs(self.layer_root)
        self.lock = threading.RLock()
        self.nodes = {}
        self.edges = {}
        self.node_shards = []
        self.edge_shards = []
        self.shard_sizes = {}
        self.outgoing_index = {}
        self.incoming_index = {}
        self._load()
        self._reindex_edges()
        self._ensure_roots()

    def node_id(self, source_id):
        return 'node:' + _hash(source_id)

    def edge_id(self, source_id, relation, target_id, evidence):
        return 'edge:' + _hash('|'.join((_u(source_id), _u(relation),
                                         _u(target_id), _u(evidence))))

    def _read_meta(self):
        path = os.path.join(self.root, 'graph_store.json')
        try:
            with open(path, 'rb') as stream:
                return json.loads(stream.read().decode('utf-8'))
        except Exception:
            return {}

    def _write_json(self, path, value):
        payload = json.dumps(value, ensure_ascii=True, sort_keys=True,
                             indent=2).encode('utf-8')
        if len(payload) > MAX_FILE_BYTES:
            raise ValueError('Research graph index exceeds 99 MiB')
        temp = path + '.tmp'
        with open(temp, 'wb') as stream:
            stream.write(payload)
            stream.flush()
            try:
                os.fsync(stream.fileno())
            except Exception:
                pass
        if os.path.exists(path):
            os.remove(path)
        os.rename(temp, path)

    def _load_rows(self, names, target):
        for name in names:
            if os.path.basename(_u(name)) != _u(name):
                continue
            path = os.path.join(self.root, _u(name))
            if not os.path.isfile(path):
                continue
            with open(path, 'rb') as stream:
                for line in stream:
                    try:
                        row = json.loads(line.decode('utf-8'))
                    except Exception:
                        continue
                    if isinstance(row, dict) and row.get('id'):
                        target[_u(row['id'])] = row

    def _load(self):
        if not os.path.isdir(self.root):
            os.makedirs(self.root)
        meta = self._read_meta()
        self.node_shards = list(meta.get('node_shards', []))
        self.edge_shards = list(meta.get('edge_shards', []))
        self._load_rows(self.node_shards, self.nodes)
        self._load_rows(self.edge_shards, self.edges)
        for name in self.node_shards + self.edge_shards:
            path = os.path.join(self.root, _u(name))
            try:
                self.shard_sizes[_u(name)] = os.path.getsize(path)
            except OSError:
                self.shard_sizes[_u(name)] = 0

    def _append(self, kind, row):
        shards = self.node_shards if kind == 'nodes' else self.edge_shards
        prefix = 'nodes' if kind == 'nodes' else 'edges'
        name = shards[-1] if shards else prefix + '.0001.jsonl'
        path = os.path.join(self.root, name)
        size = self.shard_sizes.get(_u(name), 0)
        payload = json.dumps(row, ensure_ascii=True, sort_keys=True,
                             separators=(',', ':')).encode('utf-8') + b'\n'
        if len(payload) > MAX_FILE_BYTES:
            raise ValueError('Research graph row exceeds 99 MiB')
        if size and size + len(payload) > SHARD_BYTES:
            name = '%s.%04d.jsonl' % (prefix, len(shards) + 1)
            path = os.path.join(self.root, name)
            size = 0
        new_shard = name not in shards
        # Persist the row before publishing a new shard in the manifest. If
        # the manifest write fails, roll back the in-memory registration and
        # remove the orphan shard so a later append can safely retry.
        with open(path, 'ab') as stream:
            stream.write(payload)
        self.shard_sizes[_u(name)] = size + len(payload)
        if new_shard:
            shards.append(name)
            try:
                # The manifest changes only when a shard is created; avoid
                # rewriting it for every individual graph row.
                self._write_json(os.path.join(self.root, 'graph_store.json'), {
                    'schema_version': 1, 'node_shards': self.node_shards,
                    'edge_shards': self.edge_shards, 'updated_utc': _now()})
            except Exception:
                shards.pop()
                self.shard_sizes.pop(_u(name), None)
                try:
                    os.remove(path)
                except Exception:
                    pass
                raise

    def add_node(self, source_id, name, kind, source, status='DISCOVERED',
                 attributes=None, evidence=''):
        source_id = _u(source_id).strip()
        if not source_id:
            return None
        node_id = self.node_id(source_id)
        row = {'id': node_id, 'source_id': source_id,
               'name': _u(name or source_id), 'kind': _u(kind or 'unknown'),
               'source': _u(source or 'unknown'), 'status': _u(status),
               'attributes': dict(attributes or {}),
               'evidence': _u(evidence), 'updated_utc': _now()}
        with self.lock:
            old = self.nodes.get(node_id)
            if old:
                # Preserve the strongest observed status and merge metadata.
                merged = dict(old)
                merged.update(row)
                if old.get('status') in ('INSPECTED', 'VERIFIED') and status not in ('INSPECTED', 'VERIFIED'):
                    merged['status'] = old.get('status')
                merged['attributes'] = dict(old.get('attributes') or {}, **(attributes or {}))
                row = merged
                if old.get('name') == row.get('name') and old.get('kind') == row.get('kind') and old.get('source') == row.get('source') and old.get('status') == row.get('status') and old.get('attributes') == row.get('attributes') and old.get('evidence') == row.get('evidence'):
                    return node_id
            self.nodes[node_id] = row
            self._append('nodes', row)
        return node_id

    def add_edge(self, source_id, target_id, relation_type, evidence,
                 source_kind='unknown', target_kind='unknown',
                 source='unknown', status='OBSERVED'):
        source_id = _u(source_id).strip()
        target_id = _u(target_id).strip()
        relation = _u(relation_type).upper().strip()
        evidence = _u(evidence).strip()
        if not source_id or not target_id or relation not in RELATION_TYPES or not evidence:
            return None
        edge_id = self.edge_id(source_id, relation, target_id, evidence)
        row = {'id': edge_id, 'source_id': source_id, 'target_id': target_id,
               'relation_type': relation, 'evidence': evidence,
               'source': _u(source), 'status': _u(status),
               'updated_utc': _now()}
        with self.lock:
            existing = self.edges.get(edge_id)
            if existing and existing.get('status') != 'SUPERSEDED':
                return edge_id
            self.edges[edge_id] = row
            self._replace_indexed_edge(
                self.outgoing_index, source_id, edge_id, row)
            self._replace_indexed_edge(
                self.incoming_index, target_id, edge_id, row)
            self._append('edges', row)
            if self.node_id(source_id) not in self.nodes:
                self.add_node(source_id, source_id, source_kind, source,
                              'DISCOVERED', evidence='edge source reference')
            if self.node_id(target_id) not in self.nodes:
                self.add_node(target_id, target_id, target_kind, source,
                              'REFERENCED_NOT_VERIFIED',
                              evidence='Referenced by observed relationship; existence not independently verified')
        return edge_id

    def _reindex_edges(self):
        self.outgoing_index = {}
        self.incoming_index = {}
        for edge in self.edges.values():
            self.outgoing_index.setdefault(edge.get('source_id'), []).append(edge)
            self.incoming_index.setdefault(edge.get('target_id'), []).append(edge)

    def _replace_indexed_edge(self, index, key, edge_id, row):
        """Replace a reactivated edge in-place instead of accumulating duplicates."""
        rows = index.get(key)
        if rows is None:
            index[key] = [row]
            return
        for position, existing in enumerate(rows):
            if existing.get('id') == edge_id:
                rows[position] = row
                return
        rows.append(row)

    def outgoing_edges(self, source_id, include_superseded=False):
        rows = self.outgoing_index.get(_u(source_id), [])
        if include_superseded:
            return list(rows)
        return [row for row in rows if row.get('status') != 'SUPERSEDED']

    def incoming_edges(self, target_id, include_superseded=False):
        rows = self.incoming_index.get(_u(target_id), [])
        if include_superseded:
            return list(rows)
        return [row for row in rows if row.get('status') != 'SUPERSEDED']

    def supersede_outgoing(self, source_id, relation_types=None):
        """Mark prior observed links inactive before replacing a source snapshot.

        Update the two affected adjacency buckets in-place. Rebuilding every
        edge index after each source snapshot made bulk refreshes unnecessarily
        expensive on large graphs.
        """
        source_id = _u(source_id)
        allowed = set(_u(value).upper() for value in relation_types or [])
        changed = 0
        rows = self.outgoing_index.get(source_id, [])
        for edge in rows:
            if edge.get('status') == 'SUPERSEDED':
                continue
            if allowed and edge.get('relation_type') not in allowed:
                continue
            # Both adjacency indexes and self.edges reference this same row
            # object. Mutating it updates all three views without a degree-sized
            # lookup, a replacement dict, or another index-list scan.
            edge['status'] = 'SUPERSEDED'
            edge['superseded_utc'] = _now()
            self._append('edges', edge)
            changed += 1
        return changed

    def supersede_outgoing_prefix(self, source_prefix):
        source_prefix = _u(source_prefix)
        changed = 0
        # The index is not mutated here; iterate its keys without allocating
        # a second list proportional to the number of graph nodes.
        for source_id in self.outgoing_index:
            if source_id.startswith(source_prefix):
                changed += self.supersede_outgoing(source_id)
        return changed

    def _ensure_roots(self):
        roots = (
            ('root:runtime', 'Live Runtime', 'research_root', 'runtime'),
            ('root:vfs', 'Virtual File System', 'research_root', 'vfs'),
            ('root:static', 'Static Project res', 'research_root', 'static'),
            ('root:resources', 'Resource Pipeline', 'research_root', 'resources'),
            ('root:contracts', 'Network Contracts', 'research_root', 'contracts'),
            ('root:api', 'API Reference', 'research_root', 'api'))
        for source_id, name, kind, source in roots:
            self.add_node(source_id, name, kind, source, 'VERIFIED',
                          evidence='Application research-source root')

    def rebuild_layers(self):
        """Recompute shortest directed BFS layers; never invent links between siblings."""
        with self.lock:
            active_edge_count = 0
            relation_types = set()
            for edge in self.edges.values():
                if edge.get('status') == 'SUPERSEDED':
                    continue
                active_edge_count += 1
                relation_types.add(edge.get('relation_type'))
            roots = sorted(source_id for source_id in (
                'root:runtime', 'root:vfs', 'root:static',
                'root:resources', 'root:contracts', 'root:api')
                if self.node_id(source_id) in self.nodes)
            levels = {}
            queue = []
            for source_id in roots:
                levels[source_id] = 0
                queue.append(source_id)
            cursor = 0
            while cursor < len(queue):
                current = queue[cursor]
                cursor += 1
                for edge in self.outgoing_index.get(current, []):
                    if edge.get('status') == 'SUPERSEDED':
                        continue
                    target = edge['target_id']
                    if target not in levels:
                        levels[target] = levels[current] + 1
                        queue.append(target)
            by_level = {}
            error_count = 0
            unknown_count = 0
            unknown_statuses = set((
                'UNKNOWN', 'UNKNOWN_INCOMPLETE_INVENTORY',
                'REFERENCED_NOT_VERIFIED', 'AMBIGUOUS_REFERENCE',
                'DISCOVERED_PATH_ONLY', 'UNAVAILABLE', 'PARTIAL',
                'INTROSPECTION_UNSUPPORTED'))
            for source_id, node in self.nodes.items():
                if node.get('kind') == 'research_error':
                    error_count += 1
                if node.get('status') in unknown_statuses:
                    unknown_count += 1
                canonical = node.get('source_id')
                level = levels.get(canonical)
                if level is None:
                    level = -1
                # Keep only stable node identifiers in the level buckets.
                # Full node copies and adjacency previews are built one at a time
                # while writing the layer shard below.
                by_level.setdefault(level, []).append(source_id)
            if not os.path.isdir(self.layer_root):
                os.makedirs(self.layer_root)
            # Publish each rebuild as a fresh generation. Keep the previous
            # generation intact until the new index has been written successfully.
            old_names = [name for name in os.listdir(self.layer_root)
                         if name.startswith('level_') and name.endswith('.jsonl')]
            generation = _hash(
                datetime.datetime.utcnow().strftime('%Y%m%d%H%M%S%f') +
                str(len(self.nodes)) + str(len(self.edges)))[:10]
            layer_meta = []
            for level in sorted(by_level.keys()):
                source_ids = sorted(by_level[level], key=lambda source_id: (
                    _u(self.nodes[source_id].get('kind')).lower(),
                    _u(self.nodes[source_id].get('name')).lower(),
                    _u(self.nodes[source_id].get('source_id')).lower()))
                prefix = 'level_%s.%s' % (
                    'unreachable' if level < 0 else '%04d' % level,
                    generation)
                files = []
                current_size = 0
                shard_index = 1
                stream = None
                status_counts = {}
                pending_count = 0
                coverage_gap_count = 0
                for source_id in source_ids:
                    node = self.nodes[source_id]
                    canonical = node.get('source_id')
                    row = dict(node)
                    row['level'] = level
                    incoming_count = 0
                    outgoing_count = 0
                    incoming_preview = []
                    outgoing_preview = []
                    for edge in self.incoming_index.get(canonical, []):
                        if edge.get('status') == 'SUPERSEDED':
                            continue
                        incoming_count += 1
                        if len(incoming_preview) < 12:
                            incoming_preview.append({
                                'source_id': edge['source_id'],
                                'relation_type': edge['relation_type'],
                                'evidence': edge['evidence'],
                                'status': edge['status']})
                    for edge in self.outgoing_index.get(canonical, []):
                        if edge.get('status') == 'SUPERSEDED':
                            continue
                        outgoing_count += 1
                        if len(outgoing_preview) < 12:
                            outgoing_preview.append({
                                'target_id': edge['target_id'],
                                'relation_type': edge['relation_type'],
                                'evidence': edge['evidence'],
                                'status': edge['status']})
                    row['incoming_count'] = incoming_count
                    row['outgoing_count'] = outgoing_count
                    row['incoming'] = incoming_preview
                    row['outgoing'] = outgoing_preview
                    payload = json.dumps(row, ensure_ascii=True, sort_keys=True,
                                         separators=(',', ':')).encode('utf-8') + b'\n'
                    if len(payload) > MAX_FILE_BYTES:
                        raise ValueError('Research graph layer row exceeds 99 MiB')
                    if stream is None or (current_size and
                                          current_size + len(payload) > SHARD_BYTES):
                        if stream is not None:
                            stream.close()
                        filename = '%s.%04d.jsonl' % (prefix, shard_index)
                        path = os.path.join(self.layer_root, filename)
                        stream = open(path, 'wb')
                        files.append(filename)
                        shard_index += 1
                        current_size = 0
                    stream.write(payload)
                    current_size += len(payload)
                    status = _u(row.get('status') or 'UNKNOWN').upper()
                    status_counts[status] = status_counts.get(status, 0) + 1
                    if status in ACTIVE_NODE_STATUSES:
                        pending_count += 1
                    if status in COVERAGE_GAP_STATUSES:
                        coverage_gap_count += 1
                if stream is not None:
                    stream.close()
                settled_count = max(0, len(source_ids) - pending_count)
                completion = (100.0 * settled_count / len(source_ids)) if source_ids else 100.0
                if pending_count:
                    layer_state = 'IN_PROGRESS'
                elif coverage_gap_count:
                    layer_state = 'COMPLETE_WITH_GAPS'
                else:
                    layer_state = 'COMPLETE'
                layer_meta.append({
                    'level': level, 'files': files,
                    'file': files[0] if files else '',
                    'node_count': len(source_ids),
                    'status_counts': status_counts,
                    'settled_count': settled_count,
                    'pending_count': pending_count,
                    'coverage_gap_count': coverage_gap_count,
                    'completion_percent': round(completion, 2),
                    'state': layer_state})
            reachable_layers = [row for row in layer_meta if row.get('level', -1) >= 0]
            next_open_level = None
            deepest_complete_level = -1
            for layer_row in reachable_layers:
                if layer_row.get('pending_count', 0):
                    if next_open_level is None:
                        next_open_level = layer_row.get('level')
                    break
                deepest_complete_level = layer_row.get('level', deepest_complete_level)
            unreachable_count = len(by_level.get(-1, []))
            index = {'schema_version': 1, 'updated_utc': _now(),
                     'node_count': len(self.nodes), 'edge_count': active_edge_count,
                     'superseded_edge_count': len(self.edges) - active_edge_count,
                     'error_count': error_count, 'unknown_count': unknown_count,
                     'unreachable_node_count': unreachable_count,
                     'root_count': len(roots), 'layers': layer_meta,
                     'next_open_level': next_open_level,
                     'deepest_complete_level': deepest_complete_level,
                     'layer_policy': 'Breadth-first barrier: inspect every discovered node at a level before advancing to deeper nodes; preserve explicit unknowns and errors as coverage gaps.',
                     'relation_types': sorted(relation_types),
                     'policy': 'Directed breadth-first layers from explicit source roots. Unreachable nodes remain level -1; no inferred edges.'}
            self._write_json(os.path.join(self.root, 'graph_index.json'), index)
            # The new index now points only at the completed generation.
            # Old files can be removed without risking the last valid index.
            active_files = set()
            for layer_row in layer_meta:
                active_files.update(layer_row.get('files', []))
            for name in old_names:
                if name in active_files:
                    continue
                try:
                    os.remove(os.path.join(self.layer_root, name))
                except Exception:
                    pass
            return index

    def read_layer(self, filename):
        """Read one layer shard or all shards described by a layer metadata row."""
        names = (filename.get('files', []) if isinstance(filename, dict)
                 else [filename])
        rows = []
        for name in names:
            name = _u(name)
            if os.path.basename(name) != name:
                raise ValueError('Invalid graph layer filename')
            path = os.path.join(self.layer_root, name)
            if not os.path.isfile(path):
                continue
            with open(path, 'rb') as stream:
                for line in stream:
                    try:
                        row = json.loads(line.decode('utf-8'))
                        if isinstance(row, dict):
                            rows.append(row)
                    except Exception:
                        continue
        return rows
