# items.components.legacy_stuff runtime API

- Module: items.components.legacy_stuff
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:05Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### items.components.legacy_stuff

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "IS_COMMON_ENV", 
    "LegacyStuff", 
    "NoLegacyStuff", 
    "SoftException", 
    "SupportedLegacyStuff", 
    "_IS_LEGACY_STUFF_SUPPORTED", 
    "absolute_import"
  ]
}

### items.components.legacy_stuff.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.legacy_stuff.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.legacy_stuff.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.legacy_stuff.IS_COMMON_ENV

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.components.legacy_stuff.LegacyStuff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "keys", 
    "pop", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.legacy_stuff.LegacyStuff.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.LegacyStuff.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.LegacyStuff.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "k", 
      "d"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.LegacyStuff.has_key

- Kind: method
- Signature: (self, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "k"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.LegacyStuff.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.LegacyStuff.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.LegacyStuff.pop

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.legacy_stuff.LegacyStuff.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.components.legacy_stuff.LegacyStuff.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.LegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "keys", 
    "pop", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.legacy_stuff.NoLegacyStuff.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "k", 
      "d"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff.has_key

- Kind: method
- Signature: (self, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "k"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff.pop

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.legacy_stuff.NoLegacyStuff.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.components.legacy_stuff.NoLegacyStuff.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.NoLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### items.components.legacy_stuff.SupportedLegacyStuff

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "copy", 
    "get", 
    "has_key", 
    "items", 
    "keys", 
    "pop", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.components.legacy_stuff.SupportedLegacyStuff.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "k", 
      "d"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.has_key

- Kind: method
- Signature: (self, k)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "k"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.pop

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### items.components.legacy_stuff.SupportedLegacyStuff.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.components.legacy_stuff.SupportedLegacyStuff", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/legacy_stuff.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.components.legacy_stuff._IS_LEGACY_STUFF_SUPPORTED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.clear (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.copy (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.get (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.has_key (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.items (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.keys (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.pop (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.update (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.LegacyStuff.values (Runtime class dictionary)
- items.components.legacy_stuff.LegacyStuff — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.clear (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.copy (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.get (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.has_key (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.items (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.keys (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.pop (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.update (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.NoLegacyStuff.values (Runtime class dictionary)
- items.components.legacy_stuff.NoLegacyStuff — INHERITS → __builtin__.object (Runtime class __bases__)
- items.components.legacy_stuff.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.clear (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.copy (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.get (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.has_key (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.items (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.keys (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.pop (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.update (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — DECLARES_METHOD → items.components.legacy_stuff.SupportedLegacyStuff.values (Runtime class dictionary)
- items.components.legacy_stuff.SupportedLegacyStuff — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:05Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 31 relationships.
