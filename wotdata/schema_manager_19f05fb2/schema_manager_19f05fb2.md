# schema_manager runtime API

- Module: schema_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:05Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### schema_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseSchemaManager", 
    "ClientSchemaInfo", 
    "SchemaInfo", 
    "SchemaManager", 
    "_logger", 
    "absolute_import", 
    "clientFilter", 
    "g_SchemaManager", 
    "getSchemaManager", 
    "logging", 
    "typing"
  ]
}

### schema_manager.BaseSchemaManager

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

### schema_manager.BaseSchemaManager._addSchema

- Kind: method
- Signature: (self, schemaInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.BaseSchemaManager", 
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

### schema_manager.BaseSchemaManager.getModel

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.BaseSchemaManager", 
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

### schema_manager.BaseSchemaManager.getSchemaInfo

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.BaseSchemaManager", 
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

### schema_manager.BaseSchemaManager.getSchemasInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.BaseSchemaManager", 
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

### schema_manager.BaseSchemaManager.getUsedInReplayKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.BaseSchemaManager", 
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

### schema_manager.BaseSchemaManager.registerSchema

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.BaseSchemaManager", 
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

### schema_manager.ClientSchemaInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "skipValidation"
  ], 
  "bases": [
    "game_params_common.base_manager.SchemaInfo"
  ]
}

### schema_manager.SchemaInfo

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

### schema_manager.SchemaManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "getModel", 
    "registerSchema", 
    "set", 
    "update", 
    "updateSettings"
  ], 
  "bases": [
    "game_params_common.base_manager.BaseSchemaManager"
  ]
}

### schema_manager.SchemaManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.SchemaManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### schema_manager.SchemaManager.getModel

- Kind: method
- Signature: (self, schema, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.SchemaManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### schema_manager.SchemaManager.registerSchema

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.SchemaManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "schema", 
      "skipValidation"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### schema_manager.SchemaManager.set

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.SchemaManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### schema_manager.SchemaManager.update

- Kind: method
- Signature: (self, serverSettingsDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.SchemaManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettingsDiff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### schema_manager.SchemaManager.updateSettings

- Kind: method
- Signature: (self, serverSettings, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "schema_manager.SchemaManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "serverSettings", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### schema_manager._logger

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

### schema_manager.clientFilter

- Kind: function
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "params"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/game_params_common/scope.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### schema_manager.g_SchemaManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_models", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "schema_manager.SchemaManager"
}

### schema_manager.getSchemaManager

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/schema_manager.py", 
    "first_line": 108, 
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

- schema_manager.BaseSchemaManager — DECLARES_METHOD → schema_manager.BaseSchemaManager._addSchema (Runtime class dictionary)
- schema_manager.BaseSchemaManager — DECLARES_METHOD → schema_manager.BaseSchemaManager.getModel (Runtime class dictionary)
- schema_manager.BaseSchemaManager — DECLARES_METHOD → schema_manager.BaseSchemaManager.getSchemaInfo (Runtime class dictionary)
- schema_manager.BaseSchemaManager — DECLARES_METHOD → schema_manager.BaseSchemaManager.getSchemasInfo (Runtime class dictionary)
- schema_manager.BaseSchemaManager — DECLARES_METHOD → schema_manager.BaseSchemaManager.getUsedInReplayKeys (Runtime class dictionary)
- schema_manager.BaseSchemaManager — DECLARES_METHOD → schema_manager.BaseSchemaManager.registerSchema (Runtime class dictionary)
- schema_manager.BaseSchemaManager — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- schema_manager.ClientSchemaInfo — INHERITS → game_params_common.base_manager.SchemaInfo (Runtime class __bases__)
- schema_manager.SchemaInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- schema_manager.SchemaManager — DECLARES_METHOD → schema_manager.SchemaManager.clear (Runtime class dictionary)
- schema_manager.SchemaManager — DECLARES_METHOD → schema_manager.SchemaManager.getModel (Runtime class dictionary)
- schema_manager.SchemaManager — DECLARES_METHOD → schema_manager.SchemaManager.registerSchema (Runtime class dictionary)
- schema_manager.SchemaManager — DECLARES_METHOD → schema_manager.SchemaManager.set (Runtime class dictionary)
- schema_manager.SchemaManager — DECLARES_METHOD → schema_manager.SchemaManager.update (Runtime class dictionary)
- schema_manager.SchemaManager — DECLARES_METHOD → schema_manager.SchemaManager.updateSettings (Runtime class dictionary)
- schema_manager.SchemaManager — INHERITS → game_params_common.base_manager.BaseSchemaManager (Runtime class __bases__)
- schema_manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- schema_manager — EXPOSES_RUNTIME_INSTANCE → schema_manager.SchemaManager (Instance found in module global namespace)
- schema_manager — IMPORTS → logging (Runtime module namespace reference)
- schema_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:05Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 20 relationships.
