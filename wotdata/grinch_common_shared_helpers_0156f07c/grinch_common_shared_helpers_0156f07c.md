# grinch_common.shared_helpers runtime API

- Module: grinch_common.shared_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:50Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### grinch_common.shared_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "absolute_import", 
    "safeWeakProxy", 
    "splitVehiclePresentPoints", 
    "typing", 
    "weakref"
  ]
}

### grinch_common.shared_helpers.safeWeakProxy

- Kind: function
- Signature: (entity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch_common.shared_helpers.splitVehiclePresentPoints

- Kind: function
- Signature: (presents)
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

- grinch_common.shared_helpers — IMPORTS → typing (Runtime module namespace reference)
- grinch_common.shared_helpers — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:18Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
