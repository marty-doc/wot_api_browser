# -*- coding: utf-8 -*-
from __future__ import print_function

"""Compact, merge-oriented dictionaries built only from observed client evidence."""
import datetime
import hashlib
import json
import os
import re
import tempfile

SCHEMA_VERSION = 1
MAX_VARIANTS = 32
MAX_SIGHTINGS = 24
try:
    NUMBER_TYPES = (int, long, float)
except NameError:
    NUMBER_TYPES = (int, float)


def _text(value):
    if value is None:
        return ''
    try:
        return unicode(value)
    except NameError:
        return str(value)
    except Exception:
        return repr(value)


def _now():
    return datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')


def _hash(value):
    return hashlib.sha1(_text(value).encode('utf-8', 'replace')).hexdigest()


def _atomic_json(path, payload):
    parent = os.path.dirname(path)
    if not os.path.isdir(parent):
        os.makedirs(parent)
    fd, temp_path = tempfile.mkstemp(prefix='.dictionary_', dir=parent)
    try:
        stream = os.fdopen(fd, 'wb')
        try:
            stream.write(json.dumps(payload, ensure_ascii=True, sort_keys=True,
                                    indent=2).encode('utf-8'))
            stream.flush()
            try:
                os.fsync(stream.fileno())
            except Exception:
                pass
        finally:
            stream.close()
        backup = path + '.previous'
        if os.path.exists(backup):
            os.remove(backup)
        if os.path.exists(path):
            os.rename(path, backup)
        try:
            os.rename(temp_path, path)
            if os.path.exists(backup):
                os.remove(backup)
        except Exception:
            if os.path.exists(backup) and not os.path.exists(path):
                os.rename(backup, path)
            raise
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)


class ClientDictionaries(object):
    FILES = {
        'data_types': 'data_types.json',
        'file_types': 'file_types.json',
        'unknown_registry': 'unknown_registry.json'
    }

    def __init__(self, wotdata_root):
        self.root = os.path.join(os.path.abspath(wotdata_root), '_dictionaries')
        if not os.path.isdir(self.root):
            os.makedirs(self.root)
        self._ensure()

    def _path(self, name):
        return os.path.join(self.root, self.FILES[name])

    def _load(self, name):
        path = self._path(name)
        try:
            with open(path, 'rb') as stream:
                data = json.loads(stream.read().decode('utf-8'))
            if not isinstance(data, dict):
                raise ValueError('Dictionary root must be an object')
        except Exception:
            data = {'schema_version': SCHEMA_VERSION, 'records': []}
        data.setdefault('records', [])
        data['schema_version'] = SCHEMA_VERSION
        return data

    def _save(self, name, data):
        data['updated_utc'] = _now()
        _atomic_json(self._path(name), data)

    def _ensure(self):
        for name in self.FILES:
            path = self._path(name)
            if not os.path.isfile(path):
                self._save(name, {'schema_version': SCHEMA_VERSION,
                                  'records': []})
        readme = os.path.join(self.root, 'README.md')
        if not os.path.isfile(readme):
            payload = (
                '# WoT Client Dictionaries\n\n'
                'These compact dictionaries are updated from observed client evidence. '
                'Repeated values update existing records; they do not create one record '
                'per occurrence. Confirmed bounds are separate from observed bounds.\n\n'
                'Unknown items are grouped by stable structural fingerprints and retain '
                'a bounded set of example locations. Similarity is a candidate match, '
                'not proof of identical semantics.\n'
            )
            with open(readme, 'wb') as stream:
                stream.write(payload.encode('utf-8'))

    def observe_file(self, extension, path='', size=None, source='client_scan',
                     format_hint='', occurrences=1):
        extension = _text(extension).lower().strip() or '[no extension]'
        data = self._load('file_types')
        rows = data['records']
        row = next((item for item in rows
                    if item.get('extension') == extension), None)
        if row is None:
            row = {'id': 'file:' + _hash(extension)[:16],
                   'extension': extension, 'occurrences': 0,
                   'observed_minimum_size': None,
                   'observed_maximum_size': None,
                   'format': '', 'format_status': 'UNKNOWN',
                   'sources': []}
            rows.append(row)
        try:
            occurrences = max(1, int(occurrences))
        except Exception:
            occurrences = 1
        row['occurrences'] = max(int(row.get('occurrences', 0)), occurrences)
        try:
            size = int(size)
            if size >= 0:
                low = row.get('observed_minimum_size')
                high = row.get('observed_maximum_size')
                row['observed_minimum_size'] = size if low is None else min(low, size)
                row['observed_maximum_size'] = size if high is None else max(high, size)
        except Exception:
            pass
        if format_hint and not row.get('format'):
            row['format'] = _text(format_hint)[:160]
            row['format_status'] = 'OBSERVED_HINT'
        row['last_seen_utc'] = _now()
        source_text = _text(source)
        if source_text and source_text not in row['sources'] and len(row['sources']) < 8:
            row['sources'].append(source_text)
        if path:
            row['last_path'] = _text(path)[:1000]
        self._save('file_types', data)
        return row['id']

    def observe_type(self, type_name, value=None, source='', path='',
                     allowed_values=None, confirmed_minimum=None,
                     confirmed_maximum=None, confirmed_required_values=None):
        type_name = _text(type_name).strip() or 'unknown'
        key = type_name.lower()
        data = self._load('data_types')
        row = next((item for item in data['records']
                    if item.get('name', '').lower() == key), None)
        if row is None:
            row = {'id': 'type:' + _hash(key)[:16], 'name': type_name,
                   'observed_occurrences': 0,
                   'observed_minimum': None, 'observed_maximum': None,
                   'allowed_values': [], 'required_values': [],
                   'required_values_status': 'UNKNOWN', 'confirmed_minimum': None,
                   'confirmed_maximum': None, 'confidence': 'OBSERVED'}
            data['records'].append(row)
        row['observed_occurrences'] = int(row.get('observed_occurrences', 0)) + 1
        if isinstance(value, NUMBER_TYPES):
            low = row.get('observed_minimum')
            high = row.get('observed_maximum')
            row['observed_minimum'] = value if low is None else min(low, value)
            row['observed_maximum'] = value if high is None else max(high, value)
        variants = list(row.get('allowed_values', []))
        for candidate in (allowed_values or []):
            candidate = _text(candidate)[:160]
            if candidate and candidate not in variants and len(variants) < MAX_VARIANTS:
                variants.append(candidate)
        row['allowed_values'] = variants
        if confirmed_minimum is not None:
            row['confirmed_minimum'] = confirmed_minimum
            row['confidence'] = 'SOURCE_CONFIRMED'
        if confirmed_maximum is not None:
            row['confirmed_maximum'] = confirmed_maximum
            row['confidence'] = 'SOURCE_CONFIRMED'
        if confirmed_required_values is not None:
            required = list(row.get('required_values', []))
            for candidate in confirmed_required_values:
                candidate = _text(candidate)[:160]
                if candidate and candidate not in required and len(required) < MAX_VARIANTS:
                    required.append(candidate)
            row['required_values'] = required
            row['required_values_status'] = 'SOURCE_CONFIRMED'
        row['last_seen_utc'] = _now()
        if source:
            row['last_source'] = _text(source)[:160]
        if path:
            row['last_path'] = _text(path)[:1000]
        self._save('data_types', data)
        return row['id']

    def observe_unknown(self, category, label, evidence='', path='',
                        extension='', size=0, signature=''):
        category = _text(category or 'unknown').lower()
        label = _text(label or 'unidentified')[:200]
        signature = re.sub(r'[^0-9a-fA-F]', '', _text(signature)).lower()[:32]
        try:
            size = int(size or 0)
        except Exception:
            size = 0
        size_bucket = 0 if size <= 0 else (1 << max(0, size.bit_length() - 1))
        family = '|'.join([category, _text(extension).lower(),
                           str(size_bucket), signature[:8]])
        family_key = _hash(family)[:20]
        data = self._load('unknown_registry')
        row = next((item for item in data['records']
                    if item.get('family_key') == family_key), None)
        if row is None:
            row = {'id': 'unknown:' + family_key,
                   'family_key': family_key, 'category': category,
                   'label': label, 'extension': _text(extension).lower(),
                   'size_bucket': size_bucket, 'signature_prefix': signature[:8],
                   'occurrences': 0, 'examples': [], 'status': 'unresolved',
                   'candidate_matches': []}
            data['records'].append(row)
        row['occurrences'] = int(row.get('occurrences', 0)) + 1
        row['last_seen_utc'] = _now()
        if not row.get('first_seen_utc'):
            row['first_seen_utc'] = row['last_seen_utc']
        example = {'path': _text(path)[:1000],
                   'evidence': _text(evidence)[:240],
                   'signature': signature[:32], 'size': size}
        if example not in row['examples'] and len(row['examples']) < MAX_SIGHTINGS:
            row['examples'].append(example)
        self._save('unknown_registry', data)
        return row['id']
