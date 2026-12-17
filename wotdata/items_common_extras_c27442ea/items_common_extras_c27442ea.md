# items.common_extras runtime API

- Module: items.common_extras
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:57:52Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### items.common_extras

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_EDITOR", 
    "_xml", 
    "absolute_import", 
    "collections", 
    "importClass", 
    "readExtras"
  ]
}

### items.common_extras.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.common_extras.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.common_extras.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### items.common_extras.importClass

- Kind: function
- Signature: (classPath, defaultMod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "classPath", 
      "defaultMod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/extension_utils.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.common_extras.readExtras

- Kind: function
- Signature: (xmlCtx, section, subsectionName, defaultModName, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "xmlCtx", 
      "section", 
      "subsectionName", 
      "defaultModName"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/common/items/common_extras.py", 
    "first_line": 11, 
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

- items.common_extras — IMPORTS → collections (Runtime module namespace reference)
- items.common_extras — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:57:52Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
