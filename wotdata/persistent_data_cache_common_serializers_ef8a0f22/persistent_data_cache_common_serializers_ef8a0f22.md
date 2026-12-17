# persistent_data_cache_common.serializers runtime API

- Module: persistent_data_cache_common.serializers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:14Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### persistent_data_cache_common.serializers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ISerializer", 
    "WGPickleSerializer", 
    "absolute_import", 
    "defaultSerializer", 
    "typing", 
    "wg_pickle"
  ]
}

### persistent_data_cache_common.serializers.ISerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### persistent_data_cache_common.serializers.ISerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.serializers.ISerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serializedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.serializers.ISerializer.rollbackSideEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.serializers.ISerializer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.serializers.ISerializer.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.serializers.ISerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.serializers.WGPickleSerializer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "deserialize", 
    "rollbackSideEffects", 
    "serialize"
  ], 
  "bases": [
    "persistent_data_cache_common.serializers.ISerializer"
  ]
}

### persistent_data_cache_common.serializers.WGPickleSerializer.deserialize

- Kind: method
- Signature: (self, serializedData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.serializers.WGPickleSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serializedData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.serializers.WGPickleSerializer.rollbackSideEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.serializers.WGPickleSerializer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### persistent_data_cache_common.serializers.WGPickleSerializer.serialize

- Kind: method
- Signature: (self, rawData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "persistent_data_cache_common.serializers.WGPickleSerializer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rawData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/persistent_data_cache_common/serializers.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- persistent_data_cache_common.serializers.ISerializer — DECLARES_METHOD → persistent_data_cache_common.serializers.ISerializer.deserialize (Runtime class dictionary)
- persistent_data_cache_common.serializers.ISerializer — DECLARES_METHOD → persistent_data_cache_common.serializers.ISerializer.rollbackSideEffects (Runtime class dictionary)
- persistent_data_cache_common.serializers.ISerializer — DECLARES_METHOD → persistent_data_cache_common.serializers.ISerializer.serialize (Runtime class dictionary)
- persistent_data_cache_common.serializers.ISerializer — INHERITS → __builtin__.object (Runtime class __bases__)
- persistent_data_cache_common.serializers.WGPickleSerializer — DECLARES_METHOD → persistent_data_cache_common.serializers.WGPickleSerializer.deserialize (Runtime class dictionary)
- persistent_data_cache_common.serializers.WGPickleSerializer — DECLARES_METHOD → persistent_data_cache_common.serializers.WGPickleSerializer.rollbackSideEffects (Runtime class dictionary)
- persistent_data_cache_common.serializers.WGPickleSerializer — DECLARES_METHOD → persistent_data_cache_common.serializers.WGPickleSerializer.serialize (Runtime class dictionary)
- persistent_data_cache_common.serializers.WGPickleSerializer — INHERITS → persistent_data_cache_common.serializers.ISerializer (Runtime class __bases__)
- persistent_data_cache_common.serializers — IMPORTS → typing (Runtime module namespace reference)
- persistent_data_cache_common.serializers — IMPORTS → wg_pickle (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:14Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 10 relationships.
