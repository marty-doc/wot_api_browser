# game_params_common.schema runtime API

- Module: game_params_common.schema
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:41Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### game_params_common.schema

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GameParamsSchema", 
    "IS_BASEAPP", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "Schema", 
    "SchemaModelClassesType", 
    "SchemaModelType", 
    "ValidatorsType", 
    "absolute_import", 
    "typing"
  ]
}

### game_params_common.schema.GameParamsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_gameParamsKey", 
    "getModel", 
    "gpKey", 
    "readers", 
    "usedInReplay"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### game_params_common.schema.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.schema.GameParamsSchema", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/schema.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### game_params_common.schema.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game_params_common.schema.GameParamsSchema"
}

### game_params_common.schema.IS_BASEAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### game_params_common.schema.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### game_params_common.schema.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### game_params_common.schema.Schema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### game_params_common.schema.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.schema.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### game_params_common.schema.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.schema.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### game_params_common.schema.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.schema.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### game_params_common.schema.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.schema.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- game_params_common.schema.GameParamsSchema — DECLARES_METHOD → game_params_common.schema.GameParamsSchema.getModel (Runtime class dictionary)
- game_params_common.schema.GameParamsSchema — DECLARES_PROPERTY → game_params_common.schema.GameParamsSchema.gpKey (Runtime property descriptor)
- game_params_common.schema.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- game_params_common.schema.Schema — DECLARES_METHOD → game_params_common.schema.Schema._deserialize (Runtime class dictionary)
- game_params_common.schema.Schema — DECLARES_METHOD → game_params_common.schema.Schema._serialize (Runtime class dictionary)
- game_params_common.schema.Schema — DECLARES_METHOD → game_params_common.schema.Schema.deserialize (Runtime class dictionary)
- game_params_common.schema.Schema — DECLARES_METHOD → game_params_common.schema.Schema.serialize (Runtime class dictionary)
- game_params_common.schema.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- game_params_common.schema — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:41Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 9 relationships.
