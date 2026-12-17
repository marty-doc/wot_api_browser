# hints_common.common.manager runtime API

- Module: hints_common.common.manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:51:24Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### hints_common.common.manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseHintsModelsManager", 
    "HINTS_TAG", 
    "ResMgr", 
    "SCHEMA_NAME_DELIMITER", 
    "SCHEMA_TAG", 
    "_logger", 
    "_readHintsXml", 
    "absolute_import", 
    "exceptions", 
    "importlib", 
    "logging", 
    "section2dict", 
    "typing"
  ]
}

### hints_common.common.manager.BaseHintsModelsManager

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

### hints_common.common.manager.BaseHintsModelsManager._addToStorage

- Kind: method
- Signature: (self, schema, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager", 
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

### hints_common.common.manager.BaseHintsModelsManager._checkSchemaType

- Kind: method
- Signature: (self, schema)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager", 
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

### hints_common.common.manager.BaseHintsModelsManager._importSchema

- Kind: method
- Signature: (self, location)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager", 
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

### hints_common.common.manager.BaseHintsModelsManager._register

- Kind: method
- Signature: (self, schema, rawHintData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager", 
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

### hints_common.common.manager.BaseHintsModelsManager._registerFromXml

- Kind: method
- Signature: (self, xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager", 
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

### hints_common.common.manager.BaseHintsModelsManager._validateRegistered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.BaseHintsModelsManager", 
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

### hints_common.common.manager.HINTS_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.common.manager.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "addToCache", 
    "findFirstPathOccurrence", 
    "isInCache", 
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### hints_common.common.manager.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ftPath", 
      "xml"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.common.manager.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filePath", 
      "extensionsOnly"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.common.manager.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.ResMgr", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filePath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.common.manager.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.ResMgr", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 150, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.common.manager.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "hints_common.common.manager.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "resourceID", 
      "recurse"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### hints_common.common.manager.SCHEMA_NAME_DELIMITER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.common.manager.SCHEMA_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### hints_common.common.manager._logger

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

### hints_common.common.manager._readHintsXml

- Kind: function
- Signature: (xmlPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "xmlPath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/hints_common/common/manager.py", 
    "first_line": 22, 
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

- hints_common.common.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.common.manager.BaseHintsModelsManager._addToStorage (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.common.manager.BaseHintsModelsManager._checkSchemaType (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.common.manager.BaseHintsModelsManager._importSchema (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.common.manager.BaseHintsModelsManager._register (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.common.manager.BaseHintsModelsManager._registerFromXml (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager — DECLARES_METHOD → hints_common.common.manager.BaseHintsModelsManager._validateRegistered (Runtime class dictionary)
- hints_common.common.manager.BaseHintsModelsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- hints_common.common.manager.ResMgr — DECLARES_METHOD → hints_common.common.manager.ResMgr.addToCache (Runtime class dictionary)
- hints_common.common.manager.ResMgr — DECLARES_METHOD → hints_common.common.manager.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- hints_common.common.manager.ResMgr — DECLARES_METHOD → hints_common.common.manager.ResMgr.isInCache (Runtime class dictionary)
- hints_common.common.manager.ResMgr — DECLARES_METHOD → hints_common.common.manager.ResMgr.openSection (Runtime class dictionary)
- hints_common.common.manager.ResMgr — DECLARES_METHOD → hints_common.common.manager.ResMgr.purge (Runtime class dictionary)
- hints_common.common.manager.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- hints_common.common.manager — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- hints_common.common.manager — IMPORTS → dict2model.exceptions (Runtime module namespace reference)
- hints_common.common.manager — IMPORTS → importlib (Runtime module namespace reference)
- hints_common.common.manager — IMPORTS → logging (Runtime module namespace reference)
- hints_common.common.manager — IMPORTS → section2dict (Runtime module namespace reference)
- hints_common.common.manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:51:24Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 19 relationships.
