# past.utils runtime API

- Module: past.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:11Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### past.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "PY2", 
    "PY3", 
    "PYPY", 
    "native", 
    "numbers", 
    "old_div", 
    "sys", 
    "with_metaclass"
  ]
}

### past.utils.PY2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.utils.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.utils.PYPY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### past.utils.native

- Kind: function
- Signature: (obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### past.utils.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### past.utils.with_metaclass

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

- past.utils — IMPORTS → numbers (Runtime module namespace reference)
- past.utils — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:11Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 2 relationships.
