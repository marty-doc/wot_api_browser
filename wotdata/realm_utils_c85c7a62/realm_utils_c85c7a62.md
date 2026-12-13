# realm_utils runtime API

- Module: realm_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:32Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### realm_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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
  "attribute_count": 7, 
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
  "owner_class": "realm_utils.ResMgr"
}

### realm_utils.ResMgr.purge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "realm_utils.ResMgr"
}

### realm_utils._ResMgrMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "callable": true
}

### realm_utils.isFileWithCurrentRealm

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### realm_utils.isFileWithRealm

- Kind: function
- Signature: (fileName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### realm_utils.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:35:32Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 5 relationships.
