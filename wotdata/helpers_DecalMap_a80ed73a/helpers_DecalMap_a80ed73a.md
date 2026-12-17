# helpers.DecalMap runtime API

- Module: helpers.DecalMap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:50:18Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### helpers.DecalMap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "DecalMap", 
    "IS_EDITOR", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "ResMgr", 
    "_readCfg", 
    "_readFloat", 
    "absolute_import", 
    "g_instance", 
    "init", 
    "material_kinds", 
    "partial", 
    "pdc", 
    "typing", 
    "viewitems"
  ]
}

### helpers.DecalMap.DecalMap

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_init", 
    "_initGroups", 
    "getIndex", 
    "getTextureSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.DecalMap.DecalMap._init

- Kind: method
- Signature: (self, config)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.DecalMap.DecalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "config"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/DecalMap.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap.DecalMap._initGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.DecalMap.DecalMap", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "config", 
      "scaleFactor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "1.0"
    ], 
    "filename": "scripts/client/helpers/DecalMap.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap.DecalMap.getIndex

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.DecalMap.DecalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/DecalMap.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap.DecalMap.getTextureSet

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.DecalMap.DecalMap", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/DecalMap.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### helpers.DecalMap.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### helpers.DecalMap._readCfg

- Kind: function
- Signature: (dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "dataSec"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/DecalMap.py", 
    "first_line": 121, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap._readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "dataSec", 
      "name", 
      "minVal", 
      "maxVal", 
      "defaultVal"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/DecalMap.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap.g_instance

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_DecalMap__texMap", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_DecalMap__textureSets", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "helpers.DecalMap.DecalMap"
}

### helpers.DecalMap.init

- Kind: function
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/DecalMap.py", 
    "first_line": 198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### helpers.DecalMap.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.DecalMap.viewitems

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

- helpers.DecalMap.DecalMap — DECLARES_METHOD → helpers.DecalMap.DecalMap._init (Runtime class dictionary)
- helpers.DecalMap.DecalMap — DECLARES_METHOD → helpers.DecalMap.DecalMap._initGroups (Runtime class dictionary)
- helpers.DecalMap.DecalMap — DECLARES_METHOD → helpers.DecalMap.DecalMap.getIndex (Runtime class dictionary)
- helpers.DecalMap.DecalMap — DECLARES_METHOD → helpers.DecalMap.DecalMap.getTextureSet (Runtime class dictionary)
- helpers.DecalMap.DecalMap — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.DecalMap.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.DecalMap — EXPOSES_RUNTIME_INSTANCE → helpers.DecalMap.DecalMap (Instance found in module global namespace)
- helpers.DecalMap — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers.DecalMap — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers.DecalMap — IMPORTS → material_kinds (Runtime module namespace reference)
- helpers.DecalMap — IMPORTS → persistent_data_cache (Runtime module namespace reference)
- helpers.DecalMap — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:50:18Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 12 relationships.
