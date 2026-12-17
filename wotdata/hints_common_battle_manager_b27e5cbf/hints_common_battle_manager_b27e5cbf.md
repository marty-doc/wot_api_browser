# hints_common.battle.manager runtime API

- Module: hints_common.battle.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:19Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### hints_common.battle.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BaseHintsModelsManager", 
    "CommonBattleHintsModelsManager", 
    "CommonHintSchema", 
    "DEFAULT_XML", 
    "HMCType", 
    "_g_manager", 
    "_logger", 
    "absolute_import", 
    "exceptions", 
    "get", 
    "init", 
    "listvalues", 
    "logging", 
    "patched_typing", 
    "typing"
  ]
}

### hints_common.battle.manager.BaseHintsModelsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_addToStorage", 
    "_checkSchemaType", 
    "_defaultSchema", 
    "_importSchema", 
    "_importedSchemas", 
    "_register", 
    "_registerFromXml", 
    "_schemaTag", 
    "_validateRegistered"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hints_common.battle.manager.BaseHintsModelsManager._addToStorage

- Kind: method
- Signature: (self, schema, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "schema", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/common/manager.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.BaseHintsModelsManager._checkSchemaType

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/common/manager.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.BaseHintsModelsManager._importSchema

- Kind: method
- Signature: (self, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "location"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/common/manager.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.BaseHintsModelsManager._register

- Kind: method
- Signature: (self, schema, rawHintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "schema", 
      "rawHintData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/common/manager.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.BaseHintsModelsManager._registerFromXml

- Kind: method
- Signature: (self, xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/common/manager.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.BaseHintsModelsManager._validateRegistered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.BaseHintsModelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/common/manager.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.CommonBattleHintsModelsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addToStorage", 
    "_checkSchemaType", 
    "_hints", 
    "_hintsBySchemas", 
    "get", 
    "getAll", 
    "getBySchema"
  ], 
  "bases": [
    "hints_common.common.manager.BaseHintsModelsManager", 
    "py2to3.patched_typing.Generic"
  ]
}

### hints_common.battle.manager.CommonBattleHintsModelsManager._addToStorage

- Kind: method
- Signature: (self, schema, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "schema", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/manager.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.CommonBattleHintsModelsManager._checkSchemaType

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/manager.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.CommonBattleHintsModelsManager.get

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/manager.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.CommonBattleHintsModelsManager.getAll

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/manager.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.CommonBattleHintsModelsManager.getBySchema

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.battle.manager.CommonBattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/manager.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.CommonHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "contextSchema", 
    "propsSchema"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints_common.battle.manager.DEFAULT_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.battle.manager._logger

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

### hints_common.battle.manager.get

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
    "filename": "scripts/common/hints_common/battle/manager.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.init

- Kind: function
- Signature: (schemaTag, defaultSchema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "schemaTag", 
      "defaultSchema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/battle/manager.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.battle.manager.listvalues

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

- hints_common.battle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.BaseHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.BaseHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.BaseHintsModelsManager._importSchema (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.BaseHintsModelsManager._register (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.BaseHintsModelsManager._registerFromXml (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.BaseHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.battle.manager.BaseHintsModelsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- hints_common.battle.manager.CommonBattleHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.CommonBattleHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.CommonBattleHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.CommonBattleHintsModelsManager.get (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.CommonBattleHintsModelsManager.getAll (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager — DECLARES_METHOD → hints_common.battle.manager.CommonBattleHintsModelsManager.getBySchema (Runtime class dictionary)
- hints_common.battle.manager.CommonBattleHintsModelsManager — INHERITS → hints_common.common.manager.BaseHintsModelsManager (Runtime class __bases__)
- hints_common.battle.manager.CommonBattleHintsModelsManager — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- hints_common.battle.manager.CommonHintSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.battle.manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.battle.manager — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- hints_common.battle.manager — IMPORTS → logging (Runtime module namespace reference)
- hints_common.battle.manager — IMPORTS → py2to3.patched_typing (Runtime module namespace reference)
- hints_common.battle.manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:19Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
