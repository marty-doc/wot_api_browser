# py2to3.patched_typing runtime API

- Module: py2to3.patched_typing
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:29Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### py2to3.patched_typing

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Generic", 
    "PY2", 
    "_RuntimeGenericMeta", 
    "abc", 
    "absolute_import", 
    "typing"
  ]
}

### py2to3.patched_typing.Generic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### py2to3.patched_typing.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### py2to3.patched_typing._RuntimeGenericMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "abc.ABCMeta"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- py2to3.patched_typing.Generic — INHERITS → __builtin__.object (Runtime class __bases__)
- py2to3.patched_typing._RuntimeGenericMeta — INHERITS → abc.ABCMeta (Runtime class __bases__)
- py2to3.patched_typing — IMPORTS → abc (Runtime module namespace reference)
- py2to3.patched_typing — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:29Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 4 relationships.
