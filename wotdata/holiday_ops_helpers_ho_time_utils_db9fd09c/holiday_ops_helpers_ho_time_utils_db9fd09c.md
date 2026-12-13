# holiday_ops.helpers.ho_time_utils runtime API

- Module: holiday_ops.helpers.ho_time_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:20Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_time_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BigWorld", 
    "ONE_DAY", 
    "absolute_import", 
    "getServerGameDay", 
    "getServerUTCTime", 
    "getStartOfNewGameDayOffset"
  ]
}

### holiday_ops.helpers.ho_time_utils.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### holiday_ops.helpers.ho_time_utils.getServerGameDay

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_time_utils.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_time_utils.getStartOfNewGameDayOffset

- Kind: function
- Signature: ()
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

- holiday_ops.helpers.ho_time_utils — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:20Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 1 relationships.
