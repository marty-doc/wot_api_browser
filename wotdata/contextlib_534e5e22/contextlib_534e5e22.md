# contextlib runtime API

- Module: contextlib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:50Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### contextlib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "GeneratorContextManager", 
    "closing", 
    "contextmanager", 
    "nested", 
    "sys", 
    "warn", 
    "wraps"
  ]
}

### contextlib.GeneratorContextManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### contextlib.closing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### contextlib.contextmanager

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### contextlib.nested

- Kind: function
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### contextlib.warn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Issue a warning, or maybe ignore it or raise an exception.

Attributes JSON:
{
  "callable": true
}

### contextlib.wraps

- Kind: function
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

- contextlib.GeneratorContextManager — INHERITS → __builtin__.object (Runtime class __bases__)
- contextlib.closing — INHERITS → __builtin__.object (Runtime class __bases__)
- contextlib — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:57Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 3 relationships.
