# gui.impl.backport.backport_time_utils runtime API

- Module: gui.impl.backport.backport_time_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:31Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.backport.backport_time_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "absolute_import", 
    "getTillTimeStringByRClass", 
    "text", 
    "time", 
    "time_utils"
  ]
}

### gui.impl.backport.backport_time_utils.getTillTimeStringByRClass

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.backport.backport_time_utils.text

- Kind: function
- Signature: (resId, *args, **kwargs)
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

- gui.impl.backport.backport_time_utils — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.backport.backport_time_utils — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:29Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
