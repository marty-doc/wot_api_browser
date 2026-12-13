# story_mode_common.helpers runtime API

- Module: story_mode_common.helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:47Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### story_mode_common.helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "DISABLE_REGULAR_OPERATIONS", 
    "LONG_INT_HALF_SHIFT", 
    "MissionType", 
    "absolute_import", 
    "getRewardActionSetId", 
    "isMissionCompleted", 
    "isMissionDisabledByABGroup", 
    "isTaskCompleted", 
    "strtobool", 
    "taskBitMask", 
    "typing"
  ]
}

### story_mode_common.helpers.DISABLE_REGULAR_OPERATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.helpers.LONG_INT_HALF_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode_common.helpers.MissionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "EVENT", 
    "ONBOARDING", 
    "REGULAR", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

### story_mode_common.helpers.getRewardActionSetId

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_common.helpers.isMissionCompleted

- Kind: function
- Signature: (progress, missionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_common.helpers.isMissionDisabledByABGroup

- Kind: function
- Signature: (mission, group, abConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_common.helpers.isTaskCompleted

- Kind: function
- Signature: (progress, missionId, taskId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_common.helpers.strtobool

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### story_mode_common.helpers.taskBitMask

- Kind: function
- Signature: (taskId)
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

- story_mode_common.helpers.MissionType — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.helpers.MissionType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:47Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 3 relationships.
