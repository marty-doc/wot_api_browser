# -*- coding: utf-8 -*-
from __future__ import print_function

"""Build a lightweight model/resource catalog from client map metadata.

No resource payloads are extracted or decoded here. Python 2.7 compatible.
"""

import json
import os
import re
import time


MODEL_EXTENSIONS = set(['.model', '.visual_processed', '.primitives_processed'])
RELATED_EXTENSIONS = set([
    '.dds', '.havok', '.vt', '.track', '.model', '.visual_processed',
    '.primitives_processed', '.mfm', '.visual', '.xml', '.xml_processed', '.png', '.tga'
])


def _text(value):
    if value is None:
        return ''
    try:
        if isinstance(value, bytes):
            return value.decode('utf-8', 'replace')
    except Exception:
        pass
    try:
        return unicode(value)
    except NameError:
        return str(value)


def _norm(path):
    return _text(path).replace(chr(92), '/').strip('/')


def _atomic_json(path, value):
    parent = os.path.dirname(path)
    if parent and not os.path.isdir(parent):
        os.makedirs(parent)
    temp = path + '.building'
    with open(temp, 'wb') as stream:
        stream.write(json.dumps(value, ensure_ascii=True, sort_keys=True,
                                indent=2).encode('utf-8'))
        stream.flush()
    if os.path.exists(path):
        os.remove(path)
    os.rename(temp, path)


def _load_map(map_paths):
    if not isinstance(map_paths, (list, tuple)):
        map_paths = [map_paths]
    rows = []
    seen = set()
    for path in map_paths:
        with open(path, 'rb') as stream:
            for raw in stream:
                if not raw.strip():
                    continue
                row = json.loads(raw.decode('utf-8'))
                source_type = _text(row.get('source_type')).lower()
                if source_type == 'package':
                    virtual_path = (row.get('member_path') or
                                    row.get('virtual_path') or
                                    row.get('path') or '')
                else:
                    virtual_path = (row.get('source_path') or
                                    row.get('virtual_path') or
                                    row.get('path') or '')
                virtual_path = _norm(virtual_path)
                if not virtual_path:
                    continue
                row['virtual_path'] = virtual_path
                row['extension'] = os.path.splitext(virtual_path)[1].lower()
                identity = (source_type, _norm(row.get('package_path')),
                            _norm(row.get('member_path')), virtual_path.lower())
                if identity in seen:
                    continue
                seen.add(identity)
                rows.append(row)
    return rows

def _resource_key(path):
    directory, filename = os.path.split(path)
    stem = os.path.splitext(filename)[0].lower()
    return directory.lower(), stem


def _vehicle_parts(path):
    parts = path.split('/')
    lowered = [part.lower() for part in parts]
    try:
        index = lowered.index('vehicles')
        if len(parts) > index + 2:
            return parts[index + 1], parts[index + 2]
    except ValueError:
        pass
    return 'Unknown', 'Other'


def build_model_catalog(client_maps_dir, wotdata_root, runtime_resources=None):
    """Build catalog from loose/PKG map rows and optional REPL observations.

    runtime_resources is a list of ResMgr-observed virtual paths. These are
    kept as a distinct source and are not merged into local-file claims.
    """
    manifest_path = os.path.join(client_maps_dir, 'client_map_manifest.json')
    with open(manifest_path, 'rb') as stream:
        manifest = json.loads(stream.read().decode('utf-8'))
    map_names = manifest.get('virtual_maps') or [manifest.get('virtual_map', '')]
    map_names = [_text(name) for name in map_names if name]
    if not map_names:
        raise ValueError('Client map manifest has no virtual map shards')
    map_paths = []
    for map_name in map_names:
        if os.path.basename(map_name) != map_name:
            raise ValueError('Unsafe virtual map name in client map manifest')
        map_path = os.path.join(client_maps_dir, map_name)
        if not os.path.isfile(map_path):
            raise IOError('Virtual map shard is missing: ' + map_path)
        map_paths.append(map_path)
    rows = _load_map(map_paths)
    for runtime_path in runtime_resources or []:
        normalized = _norm(runtime_path)
        if normalized:
            rows.append({'virtual_path': normalized,
                         'extension': os.path.splitext(normalized)[1].lower(),
                         'source_type': 'repl_runtime', 'size_bytes': 0,
                         'runtime_observed': True})

    by_directory = {}
    by_stem = {}
    for row in rows:
        path = row['virtual_path']
        directory, stem = _resource_key(path)
        by_directory.setdefault(directory, []).append(row)
        by_stem.setdefault((directory, stem), []).append(row)

    models = []
    seen = set()
    for row in rows:
        if row['extension'] != '.model':
            continue
        model_path = row['virtual_path']
        model_key = model_path.lower()
        if model_key in seen:
            continue
        seen.add(model_key)
        directory, stem = _resource_key(model_path)
        related = []
        relation_seen = set()
        # Exact stem matches are the strongest association, including files
        # in adjacent paths and archives.
        for candidate in by_stem.get((directory, stem), []):
            candidate_path = candidate['virtual_path']
            candidate_id = (candidate.get('source_type'), candidate.get('package_path'),
                            candidate.get('member_path'), candidate_path)
            if candidate_id in relation_seen:
                continue
            relation_seen.add(candidate_id)
            related.append({
                'path': candidate_path,
                'extension': candidate['extension'],
                'source_type': candidate.get('source_type', ''),
                'package_path': candidate.get('package_path', ''),
                'member_path': candidate.get('member_path', ''),
                'size_bytes': int(candidate.get('size_bytes', 0) or 0),
                'relation': 'same_basename'
            })
        # Same-folder resources are useful candidates (textures/materials,
        # Havok and auxiliary files); they are not asserted to be linked.
        for candidate in by_directory.get(directory, []):
            if candidate['extension'] not in RELATED_EXTENSIONS:
                continue
            candidate_path = candidate['virtual_path']
            candidate_id = (candidate.get('source_type'), candidate.get('package_path'),
                            candidate.get('member_path'), candidate_path)
            if candidate_id in relation_seen:
                continue
            relation_seen.add(candidate_id)
            related.append({
                'path': candidate_path,
                'extension': candidate['extension'],
                'source_type': candidate.get('source_type', ''),
                'package_path': candidate.get('package_path', ''),
                'member_path': candidate.get('member_path', ''),
                'size_bytes': int(candidate.get('size_bytes', 0) or 0),
                'relation': 'same_directory_candidate'
            })
        related.sort(key=lambda item: (item['path'].lower(), item['source_type']))
        present = set(item['extension'] for item in related)
        nation, vehicle = _vehicle_parts(model_path)
        models.append({
            'id': model_key,
            'model_path': model_path,
            'nation': nation,
            'vehicle': vehicle,
            'source_type': row.get('source_type', ''),
            'package_path': row.get('package_path', ''),
            'member_path': row.get('member_path', ''),
            'size_bytes': int(row.get('size_bytes', 0) or 0),
            'resources': related,
            'resource_counts': dict((ext, sum(1 for item in related
                if item['extension'] == ext)) for ext in sorted(present)),
            'core_resources': dict((ext, ext in present) for ext in sorted(MODEL_EXTENSIONS)),
            'association_note': 'Same basename is a strong path/name match; same-directory entries are candidates only, not proven model dependencies.'
        })

    runtime = []
    for value in runtime_resources or []:
        path = _norm(value)
        if path:
            runtime.append({'path': path, 'source_type': 'repl_runtime',
                            'evidence': 'Observed through ResMgr; not a local-file claim.'})
    runtime.sort(key=lambda item: item['path'].lower())
    models.sort(key=lambda item: (item['nation'].lower(), item['vehicle'].lower(),
                                  item['model_path'].lower()))
    catalog = {
        'schema_version': 1,
        'generated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'client_root': manifest.get('client_root', ''),
        'map_created_utc': manifest.get('created_utc', ''),
        'model_count': len(models),
        'runtime_observation_count': len(runtime),
        'models': models,
        'runtime_observations': runtime,
        'notes': [
            'Catalog generation reads resource-map metadata only; it does not extract or decode model resources.',
            'Loose files and PKG members are candidate sources. A PKG entry is not proof of engine runtime precedence.',
            'Same-directory files are listed as candidates. Confirm actual dependencies in Model Viewer using decoded references or REPL.'
        ]
    }
    output_dir = os.path.join(wotdata_root, 'Models')
    if not os.path.isdir(output_dir):
        os.makedirs(output_dir)
    _atomic_json(os.path.join(output_dir, 'catalog.json'), catalog)
    lines = ['# Model catalog', '', 'Models: %d' % len(models), '',
             'This catalog is metadata-only. Detailed decoding is on demand in Model Viewer / Exporter.', '']
    for model in models:
        lines.append('## %s / %s' % (model['nation'], model['vehicle']))
        lines.append('- Model: `%s`' % model['model_path'])
        lines.append('- Resources: %d' % len(model['resources']))
        for resource in model['resources']:
            lines.append('  - `%s` [%s; %s]' % (
                resource['path'], resource['extension'], resource['relation']))
        lines.append('')
    md_path = os.path.join(output_dir, 'catalog.md')
    temp = md_path + '.building'
    with open(temp, 'wb') as stream:
        stream.write(('\n'.join(lines) + '\n').encode('utf-8'))
    if os.path.exists(md_path):
        os.remove(md_path)
    os.rename(temp, md_path)
    return catalog
