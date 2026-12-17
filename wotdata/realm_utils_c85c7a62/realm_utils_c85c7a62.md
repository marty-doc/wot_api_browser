# realm_utils runtime API

- Module: realm_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:11:42Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### realm_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CURRENT_REALM", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "REALMS", 
    "ResMgr", 
    "_ResMgrMeta", 
    "absolute_import", 
    "getRealmFilePath", 
    "isFileWithCurrentRealm", 
    "isFileWithRealm", 
    "rmgr", 
    "with_metaclass"
  ]
}

### realm_utils.CURRENT_REALM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### realm_utils.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### realm_utils.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### realm_utils.ResMgr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "openSection", 
    "purge"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### realm_utils.ResMgr.openSection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "realm_utils.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "createIfMissing"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### realm_utils.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "realm_utils.ResMgr", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "filepath", 
      "recursive"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### realm_utils._ResMgrMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.type"
  ]
}

### realm_utils.getRealmFilePath

- Kind: function
- Signature: (filepath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "filepath"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### realm_utils.isFileWithCurrentRealm

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fileName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### realm_utils.isFileWithRealm

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "fileName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/realm_utils.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### realm_utils.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- realm_utils.ResMgr — DECLARES_METHOD → realm_utils.ResMgr.openSection (Runtime class dictionary)
- realm_utils.ResMgr — DECLARES_METHOD → realm_utils.ResMgr.purge (Runtime class dictionary)
- realm_utils.ResMgr — INHERITS → __builtin__.object (Runtime class __bases__)
- realm_utils._ResMgrMeta — INHERITS → __builtin__.type (Runtime class __bases__)
- realm_utils — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:11:42Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 5 relationships.
