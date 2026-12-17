# hints_common.prebattle.manager runtime API

- Module: hints_common.prebattle.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:25Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### hints_common.prebattle.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseHintSchema", 
    "BaseHintsModelsManager", 
    "PrebattleHintsModelsManager", 
    "_HINTS_XML", 
    "_g_manager", 
    "_logger", 
    "absolute_import", 
    "exceptions", 
    "getInstance", 
    "hintSchema", 
    "init", 
    "logging", 
    "typing", 
    "viewitems"
  ]
}

### hints_common.prebattle.manager.BaseHintSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "validateRegistered"
  ], 
  "bases": [
    "dict2model.schemas.Schema"
  ]
}

### hints_common.prebattle.manager.BaseHintSchema.validateRegistered

- Kind: method
- Signature: (self, hints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.BaseHintSchema", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/schemas.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.manager.BaseHintsModelsManager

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

### hints_common.prebattle.manager.BaseHintsModelsManager._addToStorage

- Kind: method
- Signature: (self, schema, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager", 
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

### hints_common.prebattle.manager.BaseHintsModelsManager._checkSchemaType

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager", 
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

### hints_common.prebattle.manager.BaseHintsModelsManager._importSchema

- Kind: method
- Signature: (self, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager", 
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

### hints_common.prebattle.manager.BaseHintsModelsManager._register

- Kind: method
- Signature: (self, schema, rawHintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager", 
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

### hints_common.prebattle.manager.BaseHintsModelsManager._registerFromXml

- Kind: method
- Signature: (self, xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager", 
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

### hints_common.prebattle.manager.BaseHintsModelsManager._validateRegistered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.BaseHintsModelsManager", 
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

### hints_common.prebattle.manager.PrebattleHintsModelsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_addToStorage", 
    "_checkSchemaType", 
    "_validateRegistered", 
    "iterHints"
  ], 
  "bases": [
    "hints_common.common.manager.BaseHintsModelsManager"
  ]
}

### hints_common.prebattle.manager.PrebattleHintsModelsManager._addToStorage

- Kind: method
- Signature: (self, schema, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "schema", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/manager.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.manager.PrebattleHintsModelsManager._checkSchemaType

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "schema"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/manager.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.manager.PrebattleHintsModelsManager._validateRegistered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/manager.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.manager.PrebattleHintsModelsManager.iterHints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.prebattle.manager.PrebattleHintsModelsManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/prebattle/manager.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.manager._HINTS_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.prebattle.manager._g_manager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_hints", 
      "type": "__builtin__.list"
    }
  ], 
  "class": "hints_common.prebattle.manager.PrebattleHintsModelsManager"
}

### hints_common.prebattle.manager._logger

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

### hints_common.prebattle.manager.getInstance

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
    "filename": "scripts/common/hints_common/prebattle/manager.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.manager.hintSchema

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "hints_common.prebattle.schemas.HintSchema"
}

### hints_common.prebattle.manager.init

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
    "filename": "scripts/common/hints_common/prebattle/manager.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.prebattle.manager.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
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

- hints_common.prebattle.manager.BaseHintSchema — DECLARES_METHOD → hints_common.prebattle.manager.BaseHintSchema.validateRegistered (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintSchema — INHERITS → dict2model.schemas.Schema (Runtime class __bases__)
- hints_common.prebattle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.BaseHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.BaseHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.BaseHintsModelsManager._importSchema (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.BaseHintsModelsManager._register (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.BaseHintsModelsManager._registerFromXml (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.BaseHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.prebattle.manager.BaseHintsModelsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- hints_common.prebattle.manager.PrebattleHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.PrebattleHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.prebattle.manager.PrebattleHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.PrebattleHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.prebattle.manager.PrebattleHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.PrebattleHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.prebattle.manager.PrebattleHintsModelsManager — DECLARES_METHOD → hints_common.prebattle.manager.PrebattleHintsModelsManager.iterHints (Runtime class dictionary)
- hints_common.prebattle.manager.PrebattleHintsModelsManager — INHERITS → hints_common.common.manager.BaseHintsModelsManager (Runtime class __bases__)
- hints_common.prebattle.manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.prebattle.manager — EXPOSES_RUNTIME_INSTANCE → hints_common.prebattle.manager.PrebattleHintsModelsManager (Instance found in module global namespace)
- hints_common.prebattle.manager — EXPOSES_RUNTIME_INSTANCE → hints_common.prebattle.schemas.HintSchema (Instance found in module global namespace)
- hints_common.prebattle.manager — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- hints_common.prebattle.manager — IMPORTS → logging (Runtime module namespace reference)
- hints_common.prebattle.manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:25Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 20 relationships.
