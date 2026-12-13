# _warnings runtime API

- Module: _warnings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:34Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### _warnings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

_warnings provides basic warning filtering support.
It is a helper module to speed up interpreter start-up.

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "default_action", 
    "filters", 
    "once_registry", 
    "warn", 
    "warn_explicit"
  ]
}

### _warnings.default_action

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### _warnings.warn

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Issue a warning, or maybe ignore it or raise an exception.

Attributes JSON:
{
  "callable": true
}

### _warnings.warn_explicit

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Low-level inferface to warnings functionality.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

No relationships recorded yet.

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:00Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 0 relationships.
