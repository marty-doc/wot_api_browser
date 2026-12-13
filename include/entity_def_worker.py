# -*- coding: utf-8 -*-
from __future__ import print_function
"""Evidence-preserving parser for BigWorld entity .def and entities.xml resources."""
import os
import re
import xml.etree.ElementTree as ET

ENTITY_DEF_PARSER_VERSION = 3

try:
    _UNICODE = unicode
except NameError:
    _UNICODE = str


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
    except Exception:
        return repr(value)


def _xml_input(value):
    if isinstance(value, _UNICODE):
        raw = value.encode('utf-8')
        # The text decoder already converted the source to Unicode; an old
        # encoding declaration must not make ElementTree reinterpret UTF-8.
        raw = re.sub(r'^\\s*<\\?xml[^?]*\\?>', '', raw, count=1)
        return raw
    return value


def _tag(node):
    value = _text(getattr(node, 'tag', ''))
    if '}' in value:
        value = value.rsplit('}', 1)[-1]
    return value


def _node_value(node):
    value = _text(getattr(node, 'text', '')).strip()
    if value:
        return value
    return ''


def _direct_fields(node):
    result = {}
    for child in list(node):
        name = _tag(child)
        value = _node_value(child)
        if len(list(child)):
            nested = []
            for sub in list(child):
                nested.append({'name': _tag(sub), 'value': _node_value(sub),
                               'attributes': dict(getattr(sub, 'attrib', {}) or {})})
            field_value = {'value': value, 'children': nested,
                           'attributes': dict(getattr(child, 'attrib', {}) or {})}
        else:
            field_value = value
        if name in result:
            if not isinstance(result[name], list):
                result[name] = [result[name]]
            result[name].append(field_value)
        else:
            result[name] = field_value
    return result


def _find_sections(root):
    found = {}
    stack = [root]
    while stack:
        node = stack.pop()
        name = _tag(node)
        if name and name not in found:
            found[name] = node
        children = list(node)
        for child in reversed(children):
            stack.append(child)
    return found


def _structure_index(root):
    """Flatten the full XML tree iteratively, preserving repeated sibling names."""
    rows = []
    stack = [(root, '', 0)]
    while stack:
        node, parent_path, sibling_index = stack.pop()
        name = _tag(node)
        segment = name + '[' + str(sibling_index) + ']'
        path = parent_path + '/' + segment if parent_path else segment
        children = list(node)
        rows.append({
            'path': path,
            'tag': name,
            'value': _node_value(node),
            'attributes': dict(getattr(node, 'attrib', {}) or {}),
            'child_count': len(children)
        })
        for index in range(len(children) - 1, -1, -1):
            stack.append((children[index], path, index))
    return rows


def _safe_entity_name(source_path, root):
    name = os.path.splitext(os.path.basename(_text(source_path).replace(chr(92), '/')))[0]
    if name:
        return name
    return _text(getattr(root, 'attrib', {}).get('name', ''))


def analyze_entity_definition(xml_text, source_path=''):
    """Extract exact .def declarations; unknown fields remain visible in source text."""
    result = {
        'contract_type': 'entity_definition',
        'parser_version': ENTITY_DEF_PARSER_VERSION,
        'source_path': _text(source_path),
        'entity_name': '',
        'parse_status': 'unparsed',
        'root_tag': '',
        'root_attributes': {},
        'parent_candidates': [],
        'interfaces': [],
        'properties': [],
        'method_groups': {},
        'section_names': [],
        'top_level_sections': [],
        'structure_index': [],
        'section_counts': {},
        'type_counts': {},
        'flag_counts': {},
        'warnings': []
    }
    try:
        root = ET.fromstring(_xml_input(xml_text))
    except Exception as exc:
        result['warnings'].append('XML parse failed: ' + _text(exc)[:1000])
        return result

    result['parse_status'] = 'parsed'
    result['root_tag'] = _tag(root)
    result['root_attributes'] = dict(getattr(root, 'attrib', {}) or {})
    result['structure_index'] = _structure_index(root)
    result['entity_name'] = _safe_entity_name(source_path, root)
    result['top_level_sections'] = [_tag(node) for node in list(root)]
    for key, value in result['root_attributes'].items():
        if _text(key).lower() in ('parent', 'parentname', 'base', 'basetype'):
            result['parent_candidates'].append({'field': _text(key), 'value': _text(value)})
    sections = _find_sections(root)
    result['section_names'] = sorted(sections.keys())
    for name, node in sections.items():
        result['section_counts'][name] = len(list(node))

    for name in ('Parent', 'ParentName', 'Base', 'BaseType'):
        node = sections.get(name)
        if node is not None:
            value = _node_value(node)
            if value:
                result['parent_candidates'].append({'field': name, 'value': value})

    implements = sections.get('Implements')
    if implements is not None:
        if not list(implements) and _node_value(implements):
            result['interfaces'].append({
                'name': 'Implements', 'value': _node_value(implements),
                'attributes': dict(getattr(implements, 'attrib', {}) or {}),
                'fields': {}})
        for child in list(implements):
            value = _node_value(child) or _text(getattr(child, 'attrib', {}).get('name', ''))
            result['interfaces'].append({
                'name': _text(getattr(child, 'attrib', {}).get('name')) or _tag(child), 'value': value,
                'attributes': dict(getattr(child, 'attrib', {}) or {}),
                'fields': _direct_fields(child)})

    properties = sections.get('Properties')
    if properties is not None:
        for prop in list(properties):
            fields = _direct_fields(prop)
            type_value = fields.get('Type', '')
            flags_value = fields.get('Flags', '')
            result['properties'].append({
                'name': _text(getattr(prop, 'attrib', {}).get('name')) or _tag(prop),
                'attributes': dict(getattr(prop, 'attrib', {}) or {}),
                'fields': fields})
            if isinstance(type_value, dict):
                type_value = type_value.get('value', '')
            if type_value:
                key = _text(type_value)
                result['type_counts'][key] = result['type_counts'].get(key, 0) + 1
            if isinstance(flags_value, dict):
                flags_value = flags_value.get('value', '')
            if flags_value:
                for flag in _text(flags_value).replace('|', ',').split(','):
                    flag = flag.strip()
                    if flag:
                        result['flag_counts'][flag] = result['flag_counts'].get(flag, 0) + 1

    for group_name in ('ClientMethods', 'CellMethods', 'BaseMethods'):
        group = sections.get(group_name)
        methods = []
        if group is not None:
            for method in list(group):
                methods.append({
                    'name': _text(getattr(method, 'attrib', {}).get('name')) or _tag(method),
                    'attributes': dict(getattr(method, 'attrib', {}) or {}),
                    'fields': _direct_fields(method)})
        result['method_groups'][group_name] = methods

    result['counts'] = {
        'properties': len(result['properties']),
        'interfaces': len(result['interfaces']),
        'client_methods': len(result['method_groups'].get('ClientMethods', [])),
        'cell_methods': len(result['method_groups'].get('CellMethods', [])),
        'base_methods': len(result['method_groups'].get('BaseMethods', [])),
        'sections': len(result['section_names'])
    }
    return result


def analyze_entities_registry(xml_text, source_path=''):
    """Inventory entities.xml nodes and mappings without assuming unknown semantics."""
    result = {
        'contract_type': 'entity_registry',
        'parser_version': ENTITY_DEF_PARSER_VERSION,
        'source_path': _text(source_path),
        'parse_status': 'unparsed',
        'root_tag': '',
        'root_attributes': {},
        'entries': [],
        'tag_counts': {},
        'warnings': []
    }
    try:
        root = ET.fromstring(_xml_input(xml_text))
    except Exception as exc:
        result['warnings'].append('XML parse failed: ' + _text(exc)[:1000])
        return result

    result['parse_status'] = 'parsed'
    result['root_tag'] = _tag(root)
    result['root_attributes'] = dict(getattr(root, 'attrib', {}) or {})
    stack = [(root, '', 0)]
    while stack:
        node, parent_path, sibling_index = stack.pop()
        name = _tag(node)
        segment = name + '[' + str(sibling_index) + ']'
        path = parent_path + '/' + segment if parent_path else segment
        result['tag_counts'][name] = result['tag_counts'].get(name, 0) + 1
        attrs = dict(getattr(node, 'attrib', {}) or {})
        value = _node_value(node)
        result['entries'].append({
            'path': path, 'tag': name, 'value': value,
            'attributes': attrs, 'child_count': len(list(node))})
        children = list(node)
        for index in range(len(children) - 1, -1, -1):
            stack.append((children[index], path, index))
    result['counts'] = {'entries': len(result['entries']),
                        'tags': len(result['tag_counts'])}
    return result
