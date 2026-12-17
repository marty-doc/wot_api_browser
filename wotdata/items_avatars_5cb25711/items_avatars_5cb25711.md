# items.avatars runtime API

- Module: items.avatars
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:48Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### items.avatars

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Cache", 
    "IS_CELLAPP", 
    "IS_CLIENT", 
    "ITEM_DEFS_PATH", 
    "ResMgr", 
    "_xml", 
    "absolute_import", 
    "common_extras", 
    "g_cache", 
    "init"
  ]
}

### items.avatars.Cache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "commonConfig"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### items.avatars.Cache.commonConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.avatars.Cache"
}

### items.avatars.IS_CELLAPP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.avatars.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.avatars.ITEM_DEFS_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### items.avatars.ResMgr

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

### items.avatars.ResMgr.addToCache

- Kind: method
- Signature: (ftPath, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.avatars.ResMgr", 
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

### items.avatars.ResMgr.findFirstPathOccurrence

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.avatars.ResMgr", 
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

### items.avatars.ResMgr.isInCache

- Kind: method
- Signature: (filePath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.avatars.ResMgr", 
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

### items.avatars.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.avatars.ResMgr", 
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

### items.avatars.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "items.avatars.ResMgr", 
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

### items.avatars.g_cache

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_Cache__commonConfig", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "items.avatars.Cache"
}

### items.avatars.init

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
    "filename": "scripts/common/items/avatars.py", 
    "first_line": 14, 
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

- items.avatars.Cache — DECLARES_PROPERTY → items.avatars.Cache.commonConfig (Runtime property descriptor)
- items.avatars.Cache — INHERITS → __builtin__.object (Runtime class __bases__)
- items.avatars.ResMgr — DECLARES_METHOD → items.avatars.ResMgr.addToCache (Runtime class dictionary)
- items.avatars.ResMgr — DECLARES_METHOD → items.avatars.ResMgr.findFirstPathOccurrence (Runtime class dictionary)
- items.avatars.ResMgr — DECLARES_METHOD → items.avatars.ResMgr.isInCache (Runtime class dictionary)
- items.avatars.ResMgr — DECLARES_METHOD → items.avatars.ResMgr.openSection (Runtime class dictionary)
- items.avatars.ResMgr — DECLARES_METHOD → items.avatars.ResMgr.purge (Runtime class dictionary)
- items.avatars.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- items.avatars — EXPOSES_RUNTIME_INSTANCE → items.avatars.Cache (Instance found in module global namespace)
- items.avatars — IMPORTS → items._xml (Runtime module namespace reference)
- items.avatars — IMPORTS → items.common_extras (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:48Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 11 relationships.
