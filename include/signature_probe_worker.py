# -*- coding: utf-8 -*-
from __future__ import print_function
"""Safe signature metadata and TypeError evidence parser. Never invokes targets."""
import re
import types

PARSER_VERSION = 3


def _text(value, limit=4000):
    try:
        if isinstance(value, bytes):
            value = value.decode('utf-8', 'replace')
        else:
            try:
                value = unicode(value)
            except NameError:
                value = str(value)
    except Exception:
        value = '<unavailable>'
    return value[:limit]


def _safe_default(value):
    if value is None:
        return 'None'
    if isinstance(value, bool):
        return 'True' if value else 'False'
    if isinstance(value, (int, float)):
        return _text(value, 80)
    if isinstance(value, (str, bytes)):
        return repr(_text(value, 80))
    return '<default:%s>' % _text(type(value).__name__, 80)


def python_signature_details(callable_obj):
    """Read Python function code metadata without calling the function."""
    target = getattr(callable_obj, 'im_func', callable_obj)
    code = getattr(target, 'func_code', None)
    if code is None:
        code = getattr(target, '__code__', None)
    if code is None:
        return None
    names = list(code.co_varnames[:code.co_argcount])
    defaults = getattr(target, 'func_defaults', None)
    if defaults is None:
        defaults = getattr(target, '__defaults__', None)
    defaults = list(defaults or ())
    return {
        'kind': 'python_code_object',
        'arg_count': int(code.co_argcount),
        'argument_names': names,
        'defaults': [_safe_default(value) for value in defaults],
        'varargs': bool(code.co_flags & 4),
        'varkw': bool(code.co_flags & 8),
        'filename': _text(getattr(code, 'co_filename', ''), 1000),
        'first_line': int(getattr(code, 'co_firstlineno', 0) or 0),
        'code_flags': int(code.co_flags)
    }


def parse_typeerror_signature(target, error_type, message, traceback_text=''):
    """Parse binding-level signature hints; do not infer behavior from generic errors."""
    error_type = _text(error_type, 80)
    message = _text(message, 12000)
    result = {
        'target': _text(target, 1000),
        'parser_version': PARSER_VERSION,
        'error_type': error_type,
        'raw_message': message,
        'raw_traceback': _text(traceback_text, 12000),
        'classification': 'UNCLASSIFIED_TYPEERROR',
        'signature_candidates': [],
        'argument_count': None,
        'required_argument_count': None,
        'argument_type_hint': None,
        'evidence_confidence': 'LOW',
        'traceback_frames': []
    }
    for frame_match in re.finditer(
            r'File ["\']([^"\']+)["\'], line (\d+), in ([^\r\n]+)',
            _text(traceback_text, 12000)):
        result['traceback_frames'].append({
            'file': frame_match.group(1)[:1000],
            'line': int(frame_match.group(2)),
            'function': frame_match.group(3)[:300]})
        if len(result['traceback_frames']) >= 50:
            break
    if error_type.lower() != 'typeerror':
        result['classification'] = 'NOT_TYPEERROR'
        return result

    # Boost.Python commonly emits a dedicated overload-resolution block.
    marker = 'did not match c++ signature:'
    lower = message.lower()
    if marker in lower:
        pos = lower.find(marker) + len(marker)
        block = message[pos:].strip()
        candidates = []
        for line in block.splitlines():
            line = line.strip()
            if line and (line.startswith('(') or '->' in line or ' : ' in line or
                         ('(' in line and ')' in line)):
                candidates.append(line[:2000])
            if len(candidates) >= 100:
                break
        if not candidates and block:
            candidates = [block[:8000]]
        result.update({
            'classification': 'BOOST_PYTHON_OVERLOAD_MISMATCH',
            'signature_candidates': candidates,
            'evidence_confidence': 'HIGH' if candidates else 'MEDIUM'
        })
        return result

    patterns = [
        (r'(?:expected\s+(\d+)\s+arguments?\s*,?\s*got|takes exactly\s+(\d+)\s+arguments?)', 'EXACT_ARGUMENT_COUNT'),
        (r'takes at least\s+(\d+)\s+arguments?', 'MINIMUM_ARGUMENT_COUNT'),
        (r'takes at most\s+(\d+)\s+arguments?', 'MAXIMUM_ARGUMENT_COUNT'),
        (r'takes\s+(\d+)\s+positional arguments?\s+but\s+\d+\s+were given', 'EXACT_ARGUMENT_COUNT'),
        (r'takes no arguments', 'ZERO_ARGUMENTS_ONLY')
    ]
    for pattern, classification in patterns:
        match = re.search(pattern, lower)
        if match:
            count_text = next((group for group in match.groups() if group), '0')
            count = int(count_text)
            result['classification'] = classification
            result['required_argument_count'] = count
            result['evidence_confidence'] = 'MEDIUM'
            break

    type_match = re.search(
        r'(?:argument\s+(\d+)\s+must\s+be|expected\s+)([a-zA-Z_][a-zA-Z0-9_.* -]+)',
        message, re.I)
    if type_match:
        result['classification'] = 'ARGUMENT_TYPE_HINT'
        result['argument_type_hint'] = {
            'position': int(type_match.group(1)) if type_match.group(1) else None,
            'expected_type': type_match.group(2).strip()[:200]
        }
        result['evidence_confidence'] = 'MEDIUM'

    missing = re.search(
        r'missing (\d+) required positional arguments?: (.+)',
        message, re.I)
    if missing:
        names = re.findall(r"['\"]([^'\"]+)['\"]", missing.group(2))
        result['classification'] = 'MISSING_REQUIRED_ARGUMENTS'
        result['required_argument_count'] = int(missing.group(1))
        result['argument_names'] = names[:100]
        result['evidence_confidence'] = 'MEDIUM'

    if result['classification'] == 'UNCLASSIFIED_TYPEERROR':
        result['note'] = 'May be an error raised inside the callable body; not accepted as a signature.'
    else:
        result['note'] = 'Binding/error text is a candidate for this client build; verify independently.'
    return result


def make_signature_candidate(module_name, qualified_name, callable_obj,
                             artifact_path=''):
    """Create an inspect-only candidate. It does not invoke the callable."""
    doc = ''
    try:
        doc = _text(getattr(callable_obj, '__doc__', '') or '', 4000)
    except Exception:
        pass
    details = python_signature_details(callable_obj)
    try:
        callable_type = type(callable_obj).__name__
    except Exception:
        callable_type = 'unknown'
    return {
        'module': _text(module_name, 500),
        'qualified_name': _text(qualified_name, 1200),
        'parser_version': PARSER_VERSION,
        'callable_type': _text(callable_type, 200),
        'doc': doc,
        'python_signature': details,
        'artifact': _text(artifact_path, 1000),
        'status': 'INSPECTED' if details or doc else 'SIGNATURE_UNKNOWN',
        'probe_policy': 'NO_AUTOMATIC_INVOCATION',
        'next_step': ('Parse native binding docstring or review a narrowly scoped '
                      'read-only TypeError probe; do not call arbitrary targets.')
    }
