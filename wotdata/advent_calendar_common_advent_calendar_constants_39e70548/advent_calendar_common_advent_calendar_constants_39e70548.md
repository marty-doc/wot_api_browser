# advent_calendar_common.advent_calendar_constants runtime API

- Module: advent_calendar_common.advent_calendar_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:04Z
- Symbols: 4
- Resources: 0

## Runtime symbols

### advent_calendar_common.advent_calendar_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ADVENT_POINTS_TOKEN", 
    "DoorMarkType", 
    "GAME_PARAMS_KEY"
  ]
}

### advent_calendar_common.advent_calendar_constants.ADVENT_POINTS_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### advent_calendar_common.advent_calendar_constants.DoorMarkType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NONE", 
    "NY_MODE", 
    "NY_START", 
    "RANGE", 
    "WDR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_common.advent_calendar_constants.GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar_common.advent_calendar_constants.DoorMarkType — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:04Z | runtime_introspection | Read-only REPL inventory: 4 symbols and 1 relationships.
