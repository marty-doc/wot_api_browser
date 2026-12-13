# future.moves.urllib runtime API

- Module: future.moves.urllib
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:20Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### future.moves.urllib

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "PY3", 
    "absolute_import", 
    "error", 
    "parse", 
    "request", 
    "response"
  ]
}

### future.moves.urllib.PY3

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- future.moves.urllib — IMPORTS → future.moves.urllib.error (Runtime module namespace reference)
- future.moves.urllib — IMPORTS → future.moves.urllib.parse (Runtime module namespace reference)
- future.moves.urllib — IMPORTS → future.moves.urllib.request (Runtime module namespace reference)
- future.moves.urllib — IMPORTS → future.moves.urllib.response (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:40Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 4 relationships.
