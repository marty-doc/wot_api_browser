# open_bundle_common.constants runtime API

- Module: open_bundle_common.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:07Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### open_bundle_common.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "MAX_X_COORDINATE", 
    "MAX_Y_COORDINATE", 
    "MIN_X_COORDINATE", 
    "MIN_Y_COORDINATE", 
    "OPEN_BUNDLE_CELL_TAGS", 
    "OPEN_BUNDLE_DATA_LIFETIME", 
    "OPEN_BUNDLE_FIXED_REWARD_LOGGING_OFFSET", 
    "OPEN_BUNDLE_GAME_PARAMS_KEY", 
    "OPEN_BUNDLE_MAX_CELLS", 
    "OPEN_BUNDLE_PDATA_KEY", 
    "OPEN_BUNDLE_TEMPLATES", 
    "absolute_import", 
    "timedelta"
  ]
}

### open_bundle_common.constants.MAX_X_COORDINATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle_common.constants.MAX_Y_COORDINATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle_common.constants.MIN_X_COORDINATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle_common.constants.MIN_Y_COORDINATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle_common.constants.OPEN_BUNDLE_DATA_LIFETIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### open_bundle_common.constants.OPEN_BUNDLE_FIXED_REWARD_LOGGING_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle_common.constants.OPEN_BUNDLE_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle_common.constants.OPEN_BUNDLE_MAX_CELLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### open_bundle_common.constants.OPEN_BUNDLE_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### open_bundle_common.constants.timedelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Difference between two datetime values.

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "days", 
    "max", 
    "microseconds", 
    "min", 
    "resolution", 
    "seconds", 
    "total_seconds"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- open_bundle_common.constants.timedelta — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:07Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 1 relationships.
