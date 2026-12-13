# anydbm runtime API

- Module: anydbm
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:27Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### anydbm

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_defaultmod", 
    "_errors", 
    "_mod", 
    "_name", 
    "_names", 
    "error", 
    "open"
  ]
}

### anydbm._name

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### anydbm.open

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

- anydbm — IMPORTS → dumbdbm (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:27Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
