# game_params_common.base_manager runtime API

- Module: game_params_common.base_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:40Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### game_params_common.base_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseSchemaManager", 
    "GameParamsSchema", 
    "SchemaInfo", 
    "SoftException", 
    "TSchemaInfo", 
    "_logger", 
    "absolute_import", 
    "listvalues", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

### game_params_common.base_manager.BaseSchemaManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addSchema", 
    "_schemas", 
    "_usedInReplaySchemaKeys", 
    "getModel", 
    "getSchemaInfo", 
    "getSchemasInfo", 
    "getUsedInReplayKeys", 
    "registerSchema"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### game_params_common.base_manager.BaseSchemaManager._addSchema

- Kind: method
- Signature: (self, schemaInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schemaInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/base_manager.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_common.base_manager.BaseSchemaManager.getModel

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/base_manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### game_params_common.base_manager.BaseSchemaManager.getSchemaInfo

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/base_manager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_common.base_manager.BaseSchemaManager.getSchemasInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/base_manager.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_common.base_manager.BaseSchemaManager.getUsedInReplayKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/base_manager.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### game_params_common.base_manager.BaseSchemaManager.registerSchema

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.base_manager.BaseSchemaManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/base_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### game_params_common.base_manager.GameParamsSchema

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

### game_params_common.base_manager.GameParamsSchema.getModel

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "game_params_common.base_manager.GameParamsSchema", 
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

### game_params_common.base_manager.GameParamsSchema.gpKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "game_params_common.base_manager.GameParamsSchema"
}

### game_params_common.base_manager.SchemaInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "schema"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### game_params_common.base_manager.SoftException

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

### game_params_common.base_manager._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### game_params_common.base_manager.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "d"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 719, 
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

- game_params_common.base_manager.BaseSchemaManager — DECLARES_METHOD → game_params_common.base_manager.BaseSchemaManager._addSchema (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager — DECLARES_METHOD → game_params_common.base_manager.BaseSchemaManager.getModel (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager — DECLARES_METHOD → game_params_common.base_manager.BaseSchemaManager.getSchemaInfo (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager — DECLARES_METHOD → game_params_common.base_manager.BaseSchemaManager.getSchemasInfo (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager — DECLARES_METHOD → game_params_common.base_manager.BaseSchemaManager.getUsedInReplayKeys (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager — DECLARES_METHOD → game_params_common.base_manager.BaseSchemaManager.registerSchema (Runtime class dictionary)
- game_params_common.base_manager.BaseSchemaManager — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- game_params_common.base_manager.GameParamsSchema — DECLARES_METHOD → game_params_common.base_manager.GameParamsSchema.getModel (Runtime class dictionary)
- game_params_common.base_manager.GameParamsSchema — DECLARES_PROPERTY → game_params_common.base_manager.GameParamsSchema.gpKey (Runtime property descriptor)
- game_params_common.base_manager.GameParamsSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- game_params_common.base_manager.SchemaInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- game_params_common.base_manager.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- game_params_common.base_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- game_params_common.base_manager — IMPORTS → logging (Runtime module namespace reference)
- game_params_common.base_manager — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- game_params_common.base_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:40Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 16 relationships.
