# story_mode_common.battle_results.story_mode runtime API

- Module: story_mode_common.battle_results.story_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:46Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### story_mode_common.battle_results.story_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "ENTRY_TYPE", 
    "MissionId", 
    "absolute_import"
  ]
}

### story_mode_common.battle_results.story_mode.ENTRY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ACCOUNT_ALL", 
    "ACCOUNT_SELF", 
    "ALL", 
    "COMMON", 
    "PLAYER_INFO", 
    "SERVER", 
    "VEHICLE_ALL", 
    "VEHICLE_SELF"
  ], 
  "bases": []
}

### story_mode_common.battle_results.story_mode.MissionId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "FIVE", 
    "FOUR", 
    "ONE", 
    "SEVEN", 
    "SIX", 
    "THREE", 
    "TWO", 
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

- story_mode_common.battle_results.story_mode.MissionId — INHERITS → enum.IntEnum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:46Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 1 relationships.
