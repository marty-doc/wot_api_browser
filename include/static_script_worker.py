# -*- coding: utf-8 -*-
from __future__ import print_function
"""Incremental, read-only Python source research for WoT.
Python 2.7 compatible. Client code and bytecode are parsed/decompiled only;
they are never imported, evaluated or executed by this worker.
"""
import ast
import codecs
import hashlib
import json
import os
import re
import subprocess
import shutil
import sys
import time
import zipfile

from research_exclusions import (
    is_excluded_vfs_path, is_forbidden_bigworld_target)

MAX_SOURCE_BYTES = 99 * 1024 * 1024
MAX_KB_FILE_BYTES = 99 * 1024 * 1024
ANALYSIS_VERSION = 14
MARKERS = ('scripts/', '/scripts/', 'res_mods/', 'mods/')
PY27_MAGIC = '\x03\xf3\r\n'
SUCCESS_STATUSES = ('SOURCE_PARSED', 'BYTECODE_DECOMPILED')

def _text(value):
    try:
        if isinstance(value, unicode): return value
    except NameError:
        pass
    try: return value.decode('utf-8', 'replace')
    except Exception:
        try: return str(value)
        except Exception: return '<unavailable>'

def _json_safe(value):
    """Normalize byte strings recursively before JSON/Markdown output."""
    try:
        if isinstance(value, unicode):
            return value
    except NameError:
        pass
    if isinstance(value, bytes):
        return value.decode('utf-8', 'replace')
    if isinstance(value, dict):
        return dict((_json_safe(key), _json_safe(item))
                    for key, item in value.items())
    if isinstance(value, (list, tuple)):
        return [_json_safe(item) for item in value]
    return value


def _sha(data):
    return hashlib.sha1(data).hexdigest()

def _inside(root, path):
    root = os.path.normcase(os.path.realpath(os.path.abspath(root)))
    path = os.path.normcase(os.path.realpath(os.path.abspath(path)))
    try:
        return os.path.commonpath([root, path]) == root
    except AttributeError:
        return path == root or path.startswith(root.rstrip(os.sep) + os.sep)

def _assert_workspace_outside_client(client_root, workspace, label):
    if not workspace:
        raise ValueError('%s path is required.' % label)
    if _inside(client_root, workspace):
        raise ValueError('%s must be outside the original WoT client directory: %s' %
                         (label, workspace))

def _atomic(path, payload):
    if len(payload) > MAX_KB_FILE_BYTES:
        raise ValueError('Knowledge artifact exceeds the 99 MiB per-file limit: ' + path)
    parent = os.path.dirname(path)
    if not os.path.isdir(parent): os.makedirs(parent)
    temp = path + '.tmp'
    with open(temp, 'wb') as stream:
        stream.write(payload)
        stream.flush()
        try: os.fsync(stream.fileno())
        except Exception: pass
    backup = path + '.previous'
    if os.path.exists(backup): os.remove(backup)
    if os.path.exists(path): os.rename(path, backup)
    try:
        os.rename(temp, path)
        if os.path.exists(backup): os.remove(backup)
    except Exception:
        if os.path.exists(backup) and not os.path.exists(path):
            os.rename(backup, path)
        raise

def _candidate(path):
    """Accept only Python source files at every depth beneath project-local res/."""
    normalized = _text(path).replace(chr(92), '/').lower()
    return normalized.endswith(('.py', '.pyc'))

def _expr(node):
    if node is None: return ''
    try:
        for child in ast.walk(node):
            if isinstance(child, ast.Name) and is_forbidden_bigworld_target(child.id):
                return '<excluded BigWorld API expression>'
            if isinstance(child, ast.Attribute) and is_forbidden_bigworld_target(_name(child)):
                return '<excluded BigWorld API expression>'
        value = ast.dump(node)
    except Exception:
        value = type(node).__name__
    return value[:1600]

def _name(node):
    if isinstance(node, ast.Name): return node.id
    if isinstance(node, ast.Attribute):
        parent = _name(node.value)
        return (parent + '.' if parent else '') + node.attr
    if isinstance(node, ast.Call): return _name(node.func) + '()'
    if isinstance(node, ast.Subscript): return _name(node.value)
    return ''

def _context(node):
    value = getattr(node, 'ctx', None)
    if isinstance(value, ast.Store): return 'STORE'
    if isinstance(value, ast.Del): return 'DELETE'
    return 'LOAD'

class Visitor(ast.NodeVisitor):
    def __init__(self, module):
        self.module = module
        self.scope = []
        self.scope_kinds = []
        self.bigworld_aliases = set(['bigworld'])
        self.forbidden_aliases = set()
        self.symbols, self.relationships, self.calls = [], [], []
        self.attribute_accesses, self.control_flow, self.references = [], [], []

    def _qualified(self, name):
        return '.'.join(self.scope + [name])

    def _forbidden_target(self, target):
        value = _text(target).strip().lower()
        while value.endswith('()'):
            value = value[:-2]
        parts = value.split('.')
        forbidden_names = ('quit', 'restartgame', 'disconnect',
                           'resetentitymanager', 'clearallspaces')
        if self.module.lower() == 'bigworld' and value in forbidden_names:
            return True
        if len(parts) > 1 and parts[0] in self.bigworld_aliases:
            return parts[-1] in ('quit', 'restartgame', 'disconnect',
                                 'resetentitymanager', 'clearallspaces')
        return value in self.forbidden_aliases

    def add(self, name, kind, node, extra=None):
        if self._forbidden_target(name):
            return
        qualified = self._qualified(name)
        row = {'id': qualified + '|' + kind, 'qualified_name': qualified,
               'name': name, 'kind': kind,
               'line': int(getattr(node, 'lineno', 0) or 0),
               'evidence_type': 'STATIC_SOURCE_ANALYSIS',
               'verification_status': 'SOURCE_PARSED'}
        if extra: row.update(extra)
        self.symbols.append(row)

    def _flow(self, node, kind, extra=None):
        row = {'kind': kind, 'scope': '.'.join(self.scope) or self.module,
               'line': int(getattr(node, 'lineno', 0) or 0)}
        if extra: row.update(extra)
        self.control_flow.append(row)

    def visit_ClassDef(self, node):
        base_names = []
        for base_node in node.bases:
            base_name = _name(base_node)
            if not self._forbidden_target(base_name):
                base_names.append(base_name or _expr(base_node))
        self.add(node.name, 'class', node, {
            'bases': base_names,
            'base_expressions': [_expr(x) for x in node.bases],
            'decorators': [_expr(x) for x in node.decorator_list],
            'docstring': ast.get_docstring(node) or ''})
        qualified = self._qualified(node.name)
        for base in base_names:
            self.relationships.append({
                'source_name': self.module + '.' + qualified,
                'target_name': base, 'relation_type': 'INHERITS',
                'line_number': int(node.lineno),
                'evidence': 'Class base expression in parsed source'})
        self.scope.append(node.name)
        self.scope_kinds.append('class')
        for child in node.body: self.visit(child)
        self.scope_kinds.pop()
        self.scope.pop()

    def visit_FunctionDef(self, node):
        if self._forbidden_target(node.name):
            return
        args = getattr(node, 'args', None)
        positional = []
        defaults = []
        if args is not None:
            for arg in getattr(args, 'args', []):
                positional.append(getattr(arg, 'arg', getattr(arg, 'id', '')))
            defaults = [_expr(x) for x in getattr(args, 'defaults', [])]
        decorators = [_expr(x) for x in node.decorator_list]
        decorator_names = [_name(x) for x in node.decorator_list]
        kind = ('method' if self.scope_kinds and self.scope_kinds[-1] == 'class'
                else 'function')
        if 'property' in decorator_names: kind = 'property'
        elif any(x.endswith('.setter') for x in decorator_names): kind = 'property_setter'
        elif 'classmethod' in decorator_names: kind = 'classmethod'
        elif 'staticmethod' in decorator_names: kind = 'staticmethod'
        self.add(node.name, kind, node, {
            'arguments': positional,
            'vararg': getattr(args, 'vararg', None) if args else None,
            'kwarg': getattr(args, 'kwarg', None) if args else None,
            'defaults': defaults, 'decorators': decorators,
            'return_annotation': _expr(getattr(node, 'returns', None)),
            'docstring': ast.get_docstring(node) or ''})
        self.scope.append(node.name)
        self.scope_kinds.append('function')
        for child in node.body: self.visit(child)
        self.scope_kinds.pop()
        self.scope.pop()

    def visit_Import(self, node):
        for alias in node.names:
            if alias.name.lower() == 'bigworld':
                self.bigworld_aliases.add((alias.asname or alias.name).lower())
            self.relationships.append({
                'source_name': self.module, 'target_name': alias.name,
                'alias': alias.asname or '', 'relation_type': 'IMPORTS',
                'line_number': int(node.lineno),
                'evidence': 'Import statement in parsed source'})

    def visit_ImportFrom(self, node):
        target = '.' * int(getattr(node, 'level', 0) or 0) + (node.module or '')
        imported_names = []
        for imported in node.names:
            if target.lower() == 'bigworld' and is_forbidden_bigworld_target(imported.name):
                self.forbidden_aliases.add((imported.asname or imported.name).lower())
            else:
                imported_names.append(imported)
        if not imported_names:
            return
        self.relationships.append({
            'source_name': self.module, 'target_name': target,
            'relation_type': 'IMPORTS', 'line_number': int(node.lineno),
            'imported_names': [{'name': x.name, 'alias': x.asname or ''}
                               for x in imported_names],
            'evidence': 'Import-from statement in parsed source'})

    def visit_Assign(self, node):
        value_name = _name(node.value)
        if self._forbidden_target(value_name):
            for target_node in node.targets:
                target_name = _name(target_node)
                if target_name:
                    self.forbidden_aliases.add(target_name.lower())
        self.generic_visit(node)

    def visit_Call(self, node):
        target = _name(node.func)
        if self._forbidden_target(target):
            return
        if target:
            self.calls.append({
                'source_name': '.'.join(self.scope) or self.module,
                'target_name': target, 'relation_type': 'CALLS',
                'line_number': int(getattr(node, 'lineno', 0) or 0),
                'positional_argument_count': len(node.args),
                'keyword_names': [x.arg for x in node.keywords if getattr(x, 'arg', None)],
                'evidence': 'Call expression in parsed source'})
        self.generic_visit(node)

    def visit_Attribute(self, node):
        target = _name(node)
        if self._forbidden_target(target):
            return
        if target:
            self.attribute_accesses.append({
                'scope': '.'.join(self.scope) or self.module,
                'expression': target, 'attribute': node.attr,
                'context': _context(node),
                'line_number': int(getattr(node, 'lineno', 0) or 0),
                'evidence': 'Attribute expression in parsed source'})
        self.generic_visit(node)

    def visit_Name(self, node):
        if node.id.lower() in self.forbidden_aliases:
            return
        if isinstance(getattr(node, 'ctx', None), ast.Load):
            self.references.append({
                'scope': '.'.join(self.scope) or self.module,
                'name': node.id, 'line_number': int(getattr(node, 'lineno', 0) or 0),
                'evidence': 'Name load in parsed source'})

    def visit_Assign(self, node):
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.add(target.id, 'assignment', node, {
                    'value_expression': _expr(node.value),
                    'value_node_type': type(node.value).__name__})
            elif isinstance(target, ast.Attribute):
                self._flow(node, 'ATTRIBUTE_ASSIGNMENT', {
                    'target': _name(target), 'value_expression': _expr(node.value)})
        self.generic_visit(node)

    def visit_AugAssign(self, node):
        self._flow(node, 'AUGMENTED_ASSIGNMENT', {
            'target': _name(node.target), 'operator': type(node.op).__name__,
            'value_expression': _expr(node.value)})
        self.generic_visit(node)

    def visit_Return(self, node):
        self._flow(node, 'RETURN', {'value_expression': _expr(node.value)})
        self.generic_visit(node)

    def visit_Yield(self, node):
        self._flow(node, 'YIELD', {'value_expression': _expr(node.value)})
        self.generic_visit(node)

    def visit_Raise(self, node):
        self._flow(node, 'RAISE', {'exception_expression': _expr(node.type)})
        self.generic_visit(node)

    def visit_ExceptHandler(self, node):
        self._flow(node, 'EXCEPT', {
            'exception_type': _expr(node.type),
            'target': _name(node.name) if node.name else ''})
        self.generic_visit(node)

    def visit_Try(self, node):
        self._flow(node, 'TRY')
        self.generic_visit(node)

    def visit_TryExcept(self, node):
        self._flow(node, 'TRY_EXCEPT', {'handler_count': len(node.handlers)})
        self.generic_visit(node)

    def visit_TryFinally(self, node):
        self._flow(node, 'TRY_FINALLY')
        self.generic_visit(node)

    def visit_If(self, node):
        self._flow(node, 'IF', {'test': _expr(node.test)})
        self.generic_visit(node)

    def visit_For(self, node):
        self._flow(node, 'FOR', {
            'target': _expr(node.target), 'iterator': _expr(node.iter)})
        self.generic_visit(node)

    def visit_While(self, node):
        self._flow(node, 'WHILE', {'test': _expr(node.test)})
        self.generic_visit(node)

    def visit_With(self, node):
        items = getattr(node, 'items', None)
        if items is not None:
            expressions = [_expr(x.context_expr) for x in items]
        else:
            expressions = [_expr(getattr(node, 'context_expr', None))]
        self._flow(node, 'WITH', {'context_expressions': expressions})
        self.generic_visit(node)

    def visit_Global(self, node):
        self._flow(node, 'GLOBAL', {'names': list(node.names)})

    def visit_Delete(self, node):
        self._flow(node, 'DELETE', {'targets': [_expr(x) for x in node.targets]})
        self.generic_visit(node)

    def visit_Assert(self, node):
        self._flow(node, 'ASSERT', {'test': _expr(node.test), 'message': _expr(node.msg)})
        self.generic_visit(node)

def _decode_source(raw):
    if raw.startswith('\xef\xbb\xbf'):
        raw = raw[3:]
        encoding = 'utf-8'
    else:
        encoding = ''
        header = '\n'.join(raw.splitlines()[:2])
        match = re.search(r'coding[:=][ \t]*([-\w.]+)', header)
        if match:
            encoding = match.group(1)
    if encoding:
        try:
            return codecs.decode(raw, encoding, 'replace')
        except Exception:
            pass
    try:
        return raw.decode('utf-8')
    except Exception:
        return raw.decode('latin-1', 'replace')

def _analyze(path, raw, source_type, package_path, original_sha=None):
    digest = original_sha or _sha(raw)
    module = _text(os.path.splitext(os.path.basename(path))[0])
    result = {
        'schema_version': 2, 'source_path': _text(path), 'source_type': source_type,
        'package_path': _text(package_path), 'sha1': digest,
        'analyzed_source_sha1': _sha(raw), 'size_bytes': len(raw),
        'module_name': module, 'status': 'SOURCE_PARSED',
        'module_docstring': '', 'symbols': [], 'relationships': [],
        'calls': [], 'attribute_accesses': [], 'control_flow': [],
        'references': [], 'errors': []}
    try:
        tree = ast.parse(_decode_source(raw), filename=path)
        result['module_docstring'] = ast.get_docstring(tree) or ''
        visitor = Visitor(module)
        visitor.visit(tree)
        for key in ('symbols', 'relationships', 'calls', 'attribute_accesses',
                    'control_flow', 'references'):
            result[key] = getattr(visitor, key)
    except Exception as exc:
        result['status'] = 'PARSE_ERROR'
        result['errors'].append(_text(exc)[:1200])
    return result

def _decompile_pyc(raw, work_root, record_id, client_root=None,
                  source_path=''):
    """Copy bytecode to one flat TEMP workspace, then decompile that copy."""
    result = {'status': 'unsupported', 'code': 'PYTHON_BYTECODE_VERSION_UNSUPPORTED',
              'message': '', 'output_path': '', 'input_path': '', 'details': {}}
    if not os.path.isdir(work_root):
        os.makedirs(work_root)
    basename = os.path.basename(source_path or 'module.pyc')
    basename = re.sub(r'[^A-Za-z0-9_.-]', '_', basename)[:48]
    short_id = record_id[:12]
    input_path = os.path.join(work_root, short_id + '_' + basename)
    output_path = os.path.splitext(input_path)[0] + '.py'
    # Always preserve an exact TEMP copy, including unsupported and failed
    # bytecode, so the original installation remains read-only and diagnosis
    # or a later retry does not need another client read.
    with open(input_path, 'wb') as stream:
        stream.write(raw)
        stream.flush()
    result['input_path'] = input_path
    result['details']['temp_copy_retained'] = True
    if raw[:4] != PY27_MAGIC:
        result['message'] = 'Bytecode magic %s is not Python 2.7 magic %s; no decompiler was run. TEMP copy retained.' % (
            ''.join('%02x' % ord(x) for x in raw[:4]),
            ''.join('%02x' % ord(x) for x in PY27_MAGIC))
        result['details']['actual_magic'] = ''.join('%02x' % ord(x) for x in raw[:4])
        result['details']['expected_magic'] = ''.join('%02x' % ord(x) for x in PY27_MAGIC)
        return result, None
    worker = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                          'pyc_decompiler_worker.py')
    if not os.path.isfile(worker):
        result.update({'status': 'error', 'code': 'DECOMPILER_WORKER_MISSING',
                       'message': 'include/pyc_decompiler_worker.py was not found.'})
        return result, None
    try:
        from pyc_decompiler_worker import _find_uncompyle2
        if not _find_uncompyle2():
            result.update({
                'status': 'unsupported', 'code': 'UNCOMPYLE2_NOT_INSTALLED',
                'message': 'uncompyle2 was not found for the selected Python 2.7 interpreter. Install it or set UNCOMPYLE2; TEMP copy retained.'})
            return result, None
    except Exception as exc:
        result.update({'status': 'error', 'code': 'DECOMPILER_CHECK_FAILED',
                       'message': _text(exc)[:800]})
        return result, None
    request = json.dumps({'operation': 'decompile', 'input_path': input_path,
                          'output_path': output_path, 'temp_root': work_root,
                          'client_root': client_root})
    try:
        process = subprocess.Popen(
            [sys.executable, worker, '--stdio'],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        stdout, stderr = process.communicate(request.encode('utf-8'))
        if process.returncode not in (0, 2):
            raise RuntimeError('Decompiler exit %s: %s' % (
                process.returncode, _text(stderr)[-1000:]))
        decoded = json.loads(stdout.decode('utf-8'))
        if decoded.get('status') != 'success' or not os.path.isfile(output_path):
            result.update(decoded)
            result['input_path'] = input_path
            result['details'] = dict(result.get('details', {}))
            result['details']['temp_copy_retained'] = True
            return result, None
        with open(output_path, 'rb') as stream:
            source = stream.read(MAX_SOURCE_BYTES + 1)
        if not source or len(source) > MAX_SOURCE_BYTES:
            raise ValueError('Decompiled source is empty or exceeds analysis size limit')
        result.update(decoded)
        result['status'] = 'success'
        result['input_path'] = input_path
        result['output_path'] = output_path
        result['details'] = dict(result.get('details', {}))
        result['details']['temp_copy_retained'] = False
        return result, source
    except Exception as exc:
        result.update({'status': 'error', 'code': 'DECOMPILATION_FAILED',
                       'message': _text(exc)[:1200],
                       'details': {'stderr': _text(locals().get('stderr', ''))[-1000:],
                                   'temp_copy_retained': True}})
        return result, None

def _markdown(row):
    row = _json_safe(row)
    lines = [
        u'# Static script analysis', u'',
        u'- Source: %s' % row.get('source_path', ''),
        u'- Source type: %s' % row.get('source_type', ''),
        u'- Package: %s' % row.get('package_path', ''),
        u'- SHA-1: %s' % row.get('sha1', ''),
        u'- Status: **%s**' % row.get('status', ''),
        u'- Module: %s' % row.get('module_name', ''), u'',
        u'Static evidence does not prove runtime loading, reachability or safety.', u'']
    if row.get('decompilation'):
        decomp = row['decompilation']
        lines.extend([u'## Bytecode decompilation', u'',
                      u'- Status: %s' % decomp.get('status', ''),
                      u'- Code: %s' % decomp.get('code', ''),
                      u'- Message: %s' % decomp.get('message', ''),
                      u'- Decompiled source: analyzed from an isolated TEMP copy; source copy is not retained in the knowledge base.', u''])
    lines.extend([u'## Module', u'',
                  row.get('module_docstring', '') or u'(No module docstring recorded.)',
                  u'', u'## Classes, functions, methods and assignments', u''])
    for item in row.get('symbols', []):
        lines.append(u'- %s — %s (line %s)' % (
            item.get('qualified_name'), item.get('kind'), item.get('line')))
        for key, label in (('bases', 'Bases'), ('arguments', 'Arguments'),
                           ('defaults', 'Defaults'), ('decorators', 'Decorators')):
            if item.get(key): lines.append(u'  - %s: %s' % (label, u'; '.join(item[key])))
        if item.get('docstring'):
            lines.append(u'  - Doc: %s' % item['docstring'].replace(u'\n', u' ')[:400])
    sections = [
        (u'Imports and inheritance', 'relationships'),
        (u'Function and method calls', 'calls'),
        (u'Attribute access', 'attribute_accesses'),
        (u'Control flow and exception handling', 'control_flow'),
        (u'Name references', 'references')]
    for heading, key in sections:
        lines.extend([u'', u'## ' + heading, u''])
        for item in row.get(key, []):
            if key == 'relationships':
                lines.append(u'- %s -> %s (%s, line %s)' % (
                    item.get('source_name'), item.get('target_name'),
                    item.get('relation_type'), item.get('line_number')))
            elif key == 'calls':
                lines.append(u'- %s -> %s (line %s)' % (
                    item.get('source_name'), item.get('target_name'), item.get('line_number')))
            elif key == 'attribute_accesses':
                lines.append(u'- %s [%s] (line %s)' % (
                    item.get('expression'), item.get('context'), item.get('line_number')))
            elif key == 'control_flow':
                lines.append(u'- %s in %s (line %s)' % (
                    item.get('kind'), item.get('scope'), item.get('line')))
            else:
                lines.append(u'- %s in %s (line %s)' % (
                    item.get('name'), item.get('scope'), item.get('line_number')))
    if row.get('jsonl_shards'):
        lines.extend([u'', u'## Detailed JSONL data', u'',
                      u'Large collections are stored in separate JSONL shard files:'])
        counts = row.get('collection_counts', {})
        for key, paths in sorted(row.get('jsonl_shards', {}).items()):
            lines.append(u'- %s: %s records in %s' % (
                key, counts.get(key, 0), u', '.join(paths)))
    if row.get('errors'):
        lines.extend([u'', u'## Errors', u''] + [u'- ' + x for x in row['errors']])
    return (u'\n'.join(lines) + u'\n').encode('utf-8', 'replace')

def _persist_record(base, record):
    """Write a record and spill oversized AST collections into bounded JSONL shards."""
    row = _json_safe(dict(record))
    fields = ('symbols', 'relationships', 'calls', 'attribute_accesses',
              'control_flow', 'references')
    payload = json.dumps(row, ensure_ascii=True, sort_keys=True,
                         indent=2).encode('utf-8')
    markdown = _markdown(row)
    shard_paths = []
    if len(payload) > MAX_KB_FILE_BYTES or len(markdown) > MAX_KB_FILE_BYTES:
        shards = {}
        collection_counts = {}
        for field in fields:
            values = row.get(field)
            if not isinstance(values, list) or not values:
                continue
            collection_counts[field] = len(values)
            paths = []
            chunk = []
            chunk_bytes = 0
            part = 1
            for value in values:
                line = json.dumps(_json_safe(value), ensure_ascii=True,
                                  sort_keys=True, separators=(',', ':')).encode('utf-8') + b'\n'
                if len(line) > MAX_KB_FILE_BYTES:
                    raise ValueError('Single JSONL record exceeds the 99 MiB limit: ' + field)
                if chunk and chunk_bytes + len(line) > MAX_KB_FILE_BYTES:
                    shard = base + '.' + field + '.%04d.jsonl' % part
                    _atomic(shard, b''.join(chunk))
                    paths.append(os.path.basename(shard))
                    shard_paths.append(shard)
                    part += 1
                    chunk, chunk_bytes = [], 0
                chunk.append(line)
                chunk_bytes += len(line)
            if chunk:
                shard = base + '.' + field + '.%04d.jsonl' % part
                _atomic(shard, b''.join(chunk))
                paths.append(os.path.basename(shard))
                shard_paths.append(shard)
            shards[field] = paths
            row[field] = []
        row['jsonl_shards'] = shards
        row['collection_counts'] = collection_counts
        payload = json.dumps(row, ensure_ascii=True, sort_keys=True,
                             indent=2).encode('utf-8')
        markdown = _markdown(row)
    if len(payload) > MAX_KB_FILE_BYTES:
        raise ValueError('Static analysis metadata still exceeds the 99 MiB limit.')
    if len(markdown) > MAX_KB_FILE_BYTES:
        raise ValueError('Static analysis Markdown still exceeds the 99 MiB limit.')
    _atomic(base + '.json', payload)
    _atomic(base + '.md', markdown)
    folder = os.path.dirname(base)
    prefix = os.path.basename(base) + '.'
    keep = set(os.path.basename(path) for path in shard_paths)
    for name in os.listdir(folder):
        if name.startswith(prefix) and name.endswith('.jsonl') and name not in keep:
            try:
                os.remove(os.path.join(folder, name))
            except Exception:
                pass


def _excluded_static_key(key):
    value = _text(key)
    if value.startswith('loose||'):
        relative = value.split('||', 1)[1]
    elif value.startswith('package|'):
        relative = value.rsplit('|', 1)[-1]
    else:
        relative = value
    return is_excluded_vfs_path(relative)


def scan_static_scripts(res_root, output_root, progress_callback=None,
                        stop_event=None, full_scan=False, temp_root=None):
    """Analyze .py/.pyc files and .pkg Python members beneath project-local res/."""
    res_root = os.path.realpath(os.path.abspath(res_root))
    if not os.path.isdir(res_root):
        raise IOError('Selected project res folder does not exist: ' + res_root)
    output_root = os.path.realpath(os.path.abspath(output_root))
    temp_root = os.path.realpath(os.path.abspath(
        temp_root or os.path.join(output_root, '_temp')))
    _assert_workspace_outside_client(res_root, output_root, 'Knowledge output')
    _assert_workspace_outside_client(res_root, temp_root, 'TEMP workspace')
    root = os.path.join(output_root, 'StaticScripts')
    files_root = os.path.join(root, 'files')
    work_root = os.path.join(temp_root, 'static_pyc')
    for directory in (files_root,):
        if not os.path.isdir(directory): os.makedirs(directory)
    checkpoint = os.path.join(root, 'scan_state.json')
    try:
        with open(checkpoint, 'rb') as stream: state = json.loads(stream.read().decode('utf-8'))
    except Exception: state = {'schema_version': 1, 'files': {}}
    previous = state.get('files', {})
    retained_previous = {}
    for old_key, old_value in previous.items():
        if _excluded_static_key(old_key):
            old_record_id = old_value.get('record_id') if isinstance(old_value, dict) else ''
            old_record_id_text = _text(old_record_id).lower()
            if (len(old_record_id_text) != 40 or
                    any(char not in '0123456789abcdef'
                        for char in old_record_id_text)):
                old_record_id = _sha(_text(old_key).encode('utf-8', 'replace'))
            else:
                old_record_id = old_record_id_text
            for old_extension in ('.json', '.md'):
                old_record_path = os.path.join(files_root, old_record_id + old_extension)
                try:
                    if os.path.isfile(old_record_path):
                        os.remove(old_record_path)
                except Exception:
                    pass
        else:
            retained_previous[old_key] = old_value
    previous = retained_previous
    candidates = []
    package_errors = []
    for current, dirs, names in os.walk(res_root):
        relative_dir = os.path.relpath(current, res_root).replace(chr(92), '/')
        dirs[:] = [name for name in dirs
                   if not os.path.islink(os.path.join(current, name))
                   and not (relative_dir == '.' and
                            name.lower() in ('mods', 'res_mods'))]
        for filename in names:
            path = os.path.join(current, filename)
            if os.path.islink(path):
                continue
            relative = os.path.relpath(path, res_root).replace(chr(92), '/')
            if is_excluded_vfs_path(relative):
                continue
            if _candidate(relative):
                candidates.append(('loose', relative, path, ''))
            elif filename.lower().endswith('.pkg'):
                package_relative = relative
                try:
                    archive = zipfile.ZipFile(path, 'r')
                    try:
                        seen_members = set()
                        for info in archive.infolist():
                            if info.filename.endswith('/'):
                                continue
                            member = _text(info.filename).replace(chr(92), '/').strip('/')
                            parts = member.split('/')
                            if (not member or any(part in ('', '.', '..') for part in parts)
                                    or is_excluded_vfs_path(member)
                                    or member.lower() in seen_members
                                    or not _candidate(member)):
                                continue
                            seen_members.add(member.lower())
                            candidates.append(('package', member, path, package_relative))
                    finally:
                        archive.close()
                except Exception as exc:
                    package_errors.append({'package': package_relative,
                                           'error': _text(exc)[:500]})
    # Analyze the exported project-local res/scripts tree first. Normalize
    # an optional res/ prefix in PKG members so archive copies can be matched
    # to their exported loose script by logical path and exact content hash.
    def _logical_script_path(path):
        value = _text(path).replace(chr(92), '/').lower().lstrip('/')
        if value.startswith('res/'):
            value = value[4:]
        return value

    candidates.sort(key=lambda x: (
        0 if _logical_script_path(x[1]).startswith('scripts/') else 1,
        0 if x[0] == 'loose' else 1,
        x[3].lower(), x[1].lower()))
    current_state = dict((key, value) for key, value in previous.items()
                         if _text(value.get('source_path', key.split('|')[-1])).lower().endswith(('.py', '.pyc'))
                         and value.get('source_type', 'loose') in ('loose', 'package'))
    analyzed = skipped = errors = decompiled_count = 0
    deduplicated = 0
    seen_logical_sources = {}
    needs_decompiler = unsupported_bytecode = 0
    total = len(candidates)
    for index, item in enumerate(candidates):
        if stop_event is not None and stop_event.is_set(): break
        source_type, relative, source_path, package_path = item
        digest = None
        key = u'|'.join([_text(source_type), _text(package_path), _text(relative)])
        try:
            if source_type == 'loose':
                size = os.path.getsize(source_path)
                if size > MAX_SOURCE_BYTES:
                    current_state[key] = {'status': 'SKIPPED_TOO_LARGE', 'size_bytes': size}
                    skipped += 1
                    continue
                with open(source_path, 'rb') as stream: raw = stream.read(MAX_SOURCE_BYTES + 1)
            else:
                archive = zipfile.ZipFile(source_path, 'r')
                try:
                    info = archive.getinfo(relative)
                    if info.file_size > MAX_SOURCE_BYTES:
                        current_state[key] = {'status': 'SKIPPED_TOO_LARGE',
                                              'size_bytes': info.file_size}
                        skipped += 1
                        continue
                    raw = archive.read(info)
                finally: archive.close()
            if len(raw) > MAX_SOURCE_BYTES:
                current_state[key] = {'status': 'SKIPPED_TOO_LARGE', 'size_bytes': len(raw)}
                skipped += 1
                continue
            digest = _sha(raw)
            old = previous.get(key, {})
            logical_key = _logical_script_path(relative) + '|' + os.path.splitext(relative)[1].lower() + '|' + digest
            canonical_record_id = seen_logical_sources.get(logical_key)
            if canonical_record_id:
                current_state[key] = {
                    'sha1': digest, 'analysis_version': ANALYSIS_VERSION,
                    'status': 'DUPLICATE_CONTENT',
                    'record_id': canonical_record_id,
                    'source_path': _text(relative),
                    'source_type': source_type,
                    'package_path': _text(package_path),
                    'duplicate_of': canonical_record_id}
                skipped += 1
                deduplicated += 1
                if progress_callback is not None:
                    progress_callback(index + 1, total, relative,
                                      analyzed, skipped, errors)
                continue
            old_status = old.get('status')
            terminal_unchanged = old_status in (
                SUCCESS_STATUSES + ('BYTECODE_UNSUPPORTED',
                    'BYTECODE_DECOMPILATION_ERROR',
                    'BYTECODE_DECOMPILED_PARSE_ERROR', 'PARSE_ERROR',
                    'SCAN_ERROR'))
            if old_status == 'BYTECODE_NEEDS_DECOMPILER':
                try:
                    from pyc_decompiler_worker import _find_uncompyle2
                    terminal_unchanged = not bool(_find_uncompyle2())
                except Exception:
                    terminal_unchanged = True
            if (not full_scan and old.get('sha1') == digest and
                    old.get('analysis_version') == ANALYSIS_VERSION and terminal_unchanged):
                current_state[key] = old
                record_id = old.get('record_id') or _sha(_text(key).encode('utf-8', 'replace'))
                seen_logical_sources[logical_key] = record_id
                skipped += 1
                continue
            record_id = _sha(_text(key).encode('utf-8', 'replace'))
            seen_logical_sources[logical_key] = record_id
            decompiler_temp_paths = []
            if relative.lower().endswith('.pyc'):
                decompilation, decoded_source = _decompile_pyc(
                    raw, work_root, record_id, res_root, relative)
                if decoded_source is not None:
                    decompiler_temp_paths = [decompilation.get('input_path', ''),
                                              decompilation.get('output_path', '')]
                    record = _analyze(relative, decoded_source, source_type,
                                      package_path, original_sha=digest)
                    record['status'] = ('BYTECODE_DECOMPILED'
                                        if record.get('status') == 'SOURCE_PARSED'
                                        else 'BYTECODE_DECOMPILED_PARSE_ERROR')
                    record['decompilation'] = dict(decompilation)
                    record['decompilation'].pop('output_path', None)
                    record['decompilation'].pop('input_path', None)
                    record['pyc_magic_hex'] = ''.join('%02x' % ord(x) for x in raw[:4])
                    record['bytecode_version'] = 'Python 2.7'
                    record['bytecode_size_bytes'] = len(raw)
                    record['analysis_method'] = 'DECOMPILED_PYC_STATIC_AST'
                    record['line_number_basis'] = 'DECOMPILED_SOURCE'
                    record['decompiled_source_retained'] = False
                    decompiled_count += 1
                else:
                    code = decompilation.get('code')
                    status = ('BYTECODE_NEEDS_DECOMPILER' if code == 'UNCOMPYLE2_NOT_INSTALLED'
                              else 'BYTECODE_UNSUPPORTED' if decompilation.get('status') == 'unsupported'
                              else 'BYTECODE_DECOMPILATION_ERROR')
                    record = {
                        'schema_version': 2, 'source_path': _text(relative),
                        'source_type': source_type, 'package_path': _text(package_path),
                        'sha1': digest, 'size_bytes': len(raw),
                        'module_name': _text(os.path.splitext(os.path.basename(relative))[0]),
                        'status': status,
                        'pyc_magic_hex': ''.join('%02x' % ord(x) for x in raw[:4]),
                        'bytecode_version': 'Python 2.7' if raw[:4] == PY27_MAGIC else 'UNKNOWN',
                        'decompilation': dict((key, value) for key, value in decompilation.items()
                                              if key != 'output_path'),
                        'symbols': [], 'relationships': [], 'calls': [],
                        'attribute_accesses': [], 'control_flow': [],
                        'references': [], 'errors': []}
                    if status == 'BYTECODE_NEEDS_DECOMPILER': needs_decompiler += 1
                    elif status == 'BYTECODE_UNSUPPORTED': unsupported_bytecode += 1
                    # Count this failure once, after its record is persisted.
            else:
                record = _analyze(relative, raw, source_type, package_path)
                record['line_number_basis'] = 'SOURCE_FILE'
            base = os.path.join(files_root, record_id)
            _persist_record(base, record)
            for temp_path in decompiler_temp_paths:
                if temp_path and os.path.isfile(temp_path):
                    os.remove(temp_path)
            current_state[key] = {
                'sha1': digest, 'analysis_version': ANALYSIS_VERSION,
                'status': record.get('status'), 'record_id': record_id,
                'source_path': _text(relative), 'source_type': source_type,
                'package_path': _text(package_path)}
            analyzed += 1
            if record.get('status') in (
                    'PARSE_ERROR', 'BYTECODE_DECOMPILATION_ERROR',
                    'BYTECODE_DECOMPILED_PARSE_ERROR'):
                errors += 1
        except Exception as exc:
            record_id = _sha(_text(key).encode('utf-8', 'replace'))
            error_row = {
                'schema_version': 2,
                'status': 'SCAN_ERROR',
                'error': _text(exc)[:800],
                'source_path': _text(relative),
                'source_type': source_type,
                'package_path': _text(package_path),
                'module_name': _text(os.path.splitext(os.path.basename(relative))[0]),
                'sha1': digest or '',
                'symbols': [], 'relationships': [], 'calls': [],
                'attribute_accesses': [], 'control_flow': [],
                'references': [], 'errors': [_text(exc)[:800]]}
            if digest is not None:
                error_row['analysis_version'] = ANALYSIS_VERSION
            # Persist one diagnostic record per source. A later unchanged Scan
            # can checkpoint this SCAN_ERROR instead of appending the same
            # failure repeatedly to logs or losing its diagnostic context.
            try:
                base = os.path.join(files_root, record_id)
                _persist_record(base, error_row)
            except Exception:
                pass
            state_entry = {
                'status': 'SCAN_ERROR',
                'record_id': record_id,
                'source_path': _text(relative),
                'source_type': source_type,
                'package_path': _text(package_path)}
            if digest is not None:
                state_entry['sha1'] = digest
                state_entry['analysis_version'] = ANALYSIS_VERSION
            current_state[key] = state_entry
            errors += 1
        if progress_callback is not None:
            progress_callback(index + 1, total, relative, analyzed, skipped, errors)
    errors += len(package_errors)
    state.update({
        'schema_version': 3, 'res_root': res_root,
        'files': current_state,
        'updated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'complete': not (stop_event is not None and stop_event.is_set()),
        'package_errors': package_errors,
        'counts': {'candidates': total, 'analyzed_this_run': analyzed,
                   'unchanged_or_skipped': skipped,
                   'decompiled_this_run': decompiled_count,
                   'needs_decompiler': needs_decompiler,
                   'unsupported_bytecode': unsupported_bytecode,
                   'deduplicated_sources': deduplicated,
                   'errors': errors}})
    _atomic(checkpoint, json.dumps(
        _json_safe(state), ensure_ascii=True, sort_keys=True, indent=2).encode('utf-8'))
    manifest = {
        'schema_version': 4, 'res_root': res_root,
        'updated_utc': state['updated_utc'], 'complete': state['complete'],
        'counts': state['counts'], 'records_directory': 'files',
        'package_errors': package_errors,
        'note': ('Loose .py/.pyc files beneath project-local res/ are analyzed; '
                 'Python .py/.pyc members inside .pkg ZIP archives are also analyzed. '
                 'The project-local scripts/ tree is processed first. Identical loose/package '
                 'copies of the same logical path are analyzed once and recorded as aliases. '
                 '.wotmod archives and package members rooted at mods/ or res_mods/ '
                 'are excluded. Non-Python resources are handled by resource workers.')}
    _atomic(os.path.join(root, 'manifest.json'), json.dumps(
        _json_safe(manifest), ensure_ascii=True, sort_keys=True, indent=2).encode('utf-8'))
    return manifest
, _text(old_record_id).lower()):
                old_record_id = _sha(_text(old_key).encode('utf-8', 'replace'))
            for old_extension in ('.json', '.md'):
                old_record_path = os.path.join(files_root, old_record_id + old_extension)
                try:
                    if os.path.isfile(old_record_path):
                        os.remove(old_record_path)
                except Exception:
                    pass
        else:
            retained_previous[old_key] = old_value
    previous = retained_previous
    candidates = []
    package_errors = []
    for current, dirs, names in os.walk(res_root):
        relative_dir = os.path.relpath(current, res_root).replace(chr(92), '/')
        dirs[:] = [name for name in dirs
                   if not os.path.islink(os.path.join(current, name))
                   and not (relative_dir == '.' and
                            name.lower() in ('mods', 'res_mods'))]
        for filename in names:
            path = os.path.join(current, filename)
            if os.path.islink(path):
                continue
            relative = os.path.relpath(path, res_root).replace(chr(92), '/')
            if is_excluded_vfs_path(relative):
                continue
            if _candidate(relative):
                candidates.append(('loose', relative, path, ''))
            elif filename.lower().endswith('.pkg'):
                package_relative = relative
                try:
                    archive = zipfile.ZipFile(path, 'r')
                    try:
                        seen_members = set()
                        for info in archive.infolist():
                            if info.filename.endswith('/'):
                                continue
                            member = _text(info.filename).replace(chr(92), '/').strip('/')
                            parts = member.split('/')
                            if (not member or any(part in ('', '.', '..') for part in parts)
                                    or is_excluded_vfs_path(member)
                                    or member.lower() in seen_members
                                    or not _candidate(member)):
                                continue
                            seen_members.add(member.lower())
                            candidates.append(('package', member, path, package_relative))
                    finally:
                        archive.close()
                except Exception as exc:
                    package_errors.append({'package': package_relative,
                                           'error': _text(exc)[:500]})
    candidates.sort(key=lambda x: (x[0], x[3].lower(), x[1].lower()))
    current_state = dict((key, value) for key, value in previous.items()
                         if _text(value.get('source_path', key.split('|')[-1])).lower().endswith(('.py', '.pyc'))
                         and value.get('source_type', 'loose') in ('loose', 'package'))
    analyzed = skipped = errors = decompiled_count = 0
    needs_decompiler = unsupported_bytecode = 0
    total = len(candidates)
    for index, item in enumerate(candidates):
        if stop_event is not None and stop_event.is_set(): break
        source_type, relative, source_path, package_path = item
        digest = None
        key = u'|'.join([_text(source_type), _text(package_path), _text(relative)])
        try:
            if source_type == 'loose':
                size = os.path.getsize(source_path)
                if size > MAX_SOURCE_BYTES:
                    current_state[key] = {'status': 'SKIPPED_TOO_LARGE', 'size_bytes': size}
                    skipped += 1
                    continue
                with open(source_path, 'rb') as stream: raw = stream.read(MAX_SOURCE_BYTES + 1)
            else:
                archive = zipfile.ZipFile(source_path, 'r')
                try:
                    info = archive.getinfo(relative)
                    if info.file_size > MAX_SOURCE_BYTES:
                        current_state[key] = {'status': 'SKIPPED_TOO_LARGE',
                                              'size_bytes': info.file_size}
                        skipped += 1
                        continue
                    raw = archive.read(info)
                finally: archive.close()
            if len(raw) > MAX_SOURCE_BYTES:
                current_state[key] = {'status': 'SKIPPED_TOO_LARGE', 'size_bytes': len(raw)}
                skipped += 1
                continue
            digest = _sha(raw)
            old = previous.get(key, {})
            old_status = old.get('status')
            terminal_unchanged = old_status in (
                SUCCESS_STATUSES + ('BYTECODE_UNSUPPORTED',
                    'BYTECODE_DECOMPILATION_ERROR',
                    'BYTECODE_DECOMPILED_PARSE_ERROR', 'PARSE_ERROR',
                    'SCAN_ERROR'))
            if old_status == 'BYTECODE_NEEDS_DECOMPILER':
                try:
                    from pyc_decompiler_worker import _find_uncompyle2
                    terminal_unchanged = not bool(_find_uncompyle2())
                except Exception:
                    terminal_unchanged = True
            if (not full_scan and old.get('sha1') == digest and
                    old.get('analysis_version') == ANALYSIS_VERSION and terminal_unchanged):
                current_state[key] = old
                skipped += 1
                continue
            record_id = _sha(_text(key).encode('utf-8', 'replace'))
            decompiler_temp_paths = []
            if relative.lower().endswith('.pyc'):
                decompilation, decoded_source = _decompile_pyc(
                    raw, work_root, record_id, res_root, relative)
                if decoded_source is not None:
                    decompiler_temp_paths = [decompilation.get('input_path', ''),
                                              decompilation.get('output_path', '')]
                    record = _analyze(relative, decoded_source, source_type,
                                      package_path, original_sha=digest)
                    record['status'] = ('BYTECODE_DECOMPILED'
                                        if record.get('status') == 'SOURCE_PARSED'
                                        else 'BYTECODE_DECOMPILED_PARSE_ERROR')
                    record['decompilation'] = dict(decompilation)
                    record['decompilation'].pop('output_path', None)
                    record['decompilation'].pop('input_path', None)
                    record['pyc_magic_hex'] = ''.join('%02x' % ord(x) for x in raw[:4])
                    record['bytecode_version'] = 'Python 2.7'
                    record['bytecode_size_bytes'] = len(raw)
                    record['analysis_method'] = 'DECOMPILED_PYC_STATIC_AST'
                    record['line_number_basis'] = 'DECOMPILED_SOURCE'
                    record['decompiled_source_retained'] = False
                    decompiled_count += 1
                else:
                    code = decompilation.get('code')
                    status = ('BYTECODE_NEEDS_DECOMPILER' if code == 'UNCOMPYLE2_NOT_INSTALLED'
                              else 'BYTECODE_UNSUPPORTED' if decompilation.get('status') == 'unsupported'
                              else 'BYTECODE_DECOMPILATION_ERROR')
                    record = {
                        'schema_version': 2, 'source_path': _text(relative),
                        'source_type': source_type, 'package_path': _text(package_path),
                        'sha1': digest, 'size_bytes': len(raw),
                        'module_name': _text(os.path.splitext(os.path.basename(relative))[0]),
                        'status': status,
                        'pyc_magic_hex': ''.join('%02x' % ord(x) for x in raw[:4]),
                        'bytecode_version': 'Python 2.7' if raw[:4] == PY27_MAGIC else 'UNKNOWN',
                        'decompilation': dict((key, value) for key, value in decompilation.items()
                                              if key != 'output_path'),
                        'symbols': [], 'relationships': [], 'calls': [],
                        'attribute_accesses': [], 'control_flow': [],
                        'references': [], 'errors': []}
                    if status == 'BYTECODE_NEEDS_DECOMPILER': needs_decompiler += 1
                    elif status == 'BYTECODE_UNSUPPORTED': unsupported_bytecode += 1
                    # Count this failure once, after its record is persisted.
            else:
                record = _analyze(relative, raw, source_type, package_path)
                record['line_number_basis'] = 'SOURCE_FILE'
            base = os.path.join(files_root, record_id)
            _persist_record(base, record)
            for temp_path in decompiler_temp_paths:
                if temp_path and os.path.isfile(temp_path):
                    os.remove(temp_path)
            current_state[key] = {
                'sha1': digest, 'analysis_version': ANALYSIS_VERSION,
                'status': record.get('status'), 'record_id': record_id,
                'source_path': _text(relative), 'source_type': source_type,
                'package_path': _text(package_path)}
            analyzed += 1
            if record.get('status') in (
                    'PARSE_ERROR', 'BYTECODE_DECOMPILATION_ERROR',
                    'BYTECODE_DECOMPILED_PARSE_ERROR'):
                errors += 1
        except Exception as exc:
            record_id = _sha(_text(key).encode('utf-8', 'replace'))
            error_row = {
                'schema_version': 2,
                'status': 'SCAN_ERROR',
                'error': _text(exc)[:800],
                'source_path': _text(relative),
                'source_type': source_type,
                'package_path': _text(package_path),
                'module_name': _text(os.path.splitext(os.path.basename(relative))[0]),
                'sha1': digest or '',
                'symbols': [], 'relationships': [], 'calls': [],
                'attribute_accesses': [], 'control_flow': [],
                'references': [], 'errors': [_text(exc)[:800]]}
            if digest is not None:
                error_row['analysis_version'] = ANALYSIS_VERSION
            # Persist one diagnostic record per source. A later unchanged Scan
            # can checkpoint this SCAN_ERROR instead of appending the same
            # failure repeatedly to logs or losing its diagnostic context.
            try:
                base = os.path.join(files_root, record_id)
                _persist_record(base, error_row)
            except Exception:
                pass
            state_entry = {
                'status': 'SCAN_ERROR',
                'record_id': record_id,
                'source_path': _text(relative),
                'source_type': source_type,
                'package_path': _text(package_path)}
            if digest is not None:
                state_entry['sha1'] = digest
                state_entry['analysis_version'] = ANALYSIS_VERSION
            current_state[key] = state_entry
            errors += 1
        if progress_callback is not None:
            progress_callback(index + 1, total, relative, analyzed, skipped, errors)
    errors += len(package_errors)
    state.update({
        'schema_version': 3, 'res_root': res_root,
        'files': current_state,
        'updated_utc': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
        'complete': not (stop_event is not None and stop_event.is_set()),
        'package_errors': package_errors,
        'counts': {'candidates': total, 'analyzed_this_run': analyzed,
                   'unchanged_or_skipped': skipped,
                   'decompiled_this_run': decompiled_count,
                   'needs_decompiler': needs_decompiler,
                   'unsupported_bytecode': unsupported_bytecode,
                   'errors': errors}})
    _atomic(checkpoint, json.dumps(
        _json_safe(state), ensure_ascii=True, sort_keys=True, indent=2).encode('utf-8'))
    manifest = {
        'schema_version': 3, 'res_root': res_root,
        'updated_utc': state['updated_utc'], 'complete': state['complete'],
        'counts': state['counts'], 'records_directory': 'files',
        'package_errors': package_errors,
        'note': ('Loose .py/.pyc files beneath project-local res/ are analyzed; '
                 'Python .py/.pyc members inside .pkg ZIP archives are also analyzed. '
                 '.wotmod archives and package members rooted at mods/ or res_mods/ '
                 'are excluded. Non-Python resources are handled by resource workers.')}
    _atomic(os.path.join(root, 'manifest.json'), json.dumps(
        _json_safe(manifest), ensure_ascii=True, sort_keys=True, indent=2).encode('utf-8'))
    return manifest
