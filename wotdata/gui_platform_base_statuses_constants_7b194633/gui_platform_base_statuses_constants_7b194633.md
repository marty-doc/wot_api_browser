# gui.platform.base.statuses.constants runtime API

- Module: gui.platform.base.statuses.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:36Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.platform.base.statuses.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DEFAULT_CONTEXT", 
    "StatusTypes", 
    "enum"
  ]
}

### gui.platform.base.statuses.constants.DEFAULT_CONTEXT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.platform.base.statuses.constants.StatusTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ADDED", 
    "ADD_NEEDED", 
    "CONFIRMATION_SENT", 
    "CONFIRMED", 
    "PROCESSING", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.platform.base.statuses.constants.StatusTypes — INHERITS → enum.IntEnum (Runtime class __bases__)
- gui.platform.base.statuses.constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:36Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
