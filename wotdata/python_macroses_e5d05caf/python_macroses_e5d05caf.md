# python_macroses runtime API

- Module: python_macroses
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:30Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### python_macroses

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "LOG_ERROR", 
    "ResMgr", 
    "_MACROSES_XML", 
    "absolute_import", 
    "g_macroses", 
    "init"
  ]
}

### python_macroses.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### python_macroses._MACROSES_XML

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### python_macroses.init

- Kind: function
- Signature: ()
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

- python_macroses — IMPORTS → ResMgr (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:30Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
