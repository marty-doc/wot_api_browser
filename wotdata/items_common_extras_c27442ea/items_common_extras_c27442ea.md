# items.common_extras runtime API

- Module: items.common_extras
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:40Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### items.common_extras

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "callable": true
}

### items.common_extras.readExtras

- Kind: function
- Signature: (xmlCtx, section, subsectionName, defaultModName, **kwargs)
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

- items.common_extras — IMPORTS → collections (Runtime module namespace reference)
- items.common_extras — IMPORTS → items._xml (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:40Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 2 relationships.
