# story_mode_common.story_mode_constants runtime API

- Module: story_mode_common.story_mode_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:13:30Z
- Symbols: 35
- Resources: 0

## Runtime symbols

### story_mode_common.story_mode_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "AwarenessState", 
    "BATTLES_LIMIT_KEY", 
    "ConstInjector", 
    "DEFAULT_BATTLES_LIMIT", 
    "DEFAULT_SPAWN_GROUP", 
    "DISABLE_REGULAR_OPERATIONS", 
    "DISTRACTION_ABILITY", 
    "EQUIPMENT_STAGES", 
    "EXTENSION_NAME", 
    "EventMissionSelector", 
    "LOGGER_NAME", 
    "LONG_INT_HALF_SHIFT", 
    "MM_STORY_MODE_STATS", 
    "MM_STORY_MODE_STATS_KEY", 
    "MissionId", 
    "MissionLockCondition", 
    "MissionType", 
    "MissionsDifficulty", 
    "PLAYER_TEAM", 
    "PRIORITY", 
    "PROGRESS_PDATA_KEY", 
    "RECON_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY", 
    "SCC_AIRSTRIKE_ABILITY_HARD", 
    "SM_CONGRATULATIONS_MESSAGE", 
    "STORY_MODE_AB_FEATURE", 
    "STORY_MODE_BONUS_TYPES", 
    "STORY_MODE_GUI_TYPE_BY_BONUS_TYPE", 
    "STORY_MODE_PDATA_KEY", 
    "TaskId", 
    "VEHICLE_BUNKER_TURRET_TAG", 
    "absolute_import", 
    "constants", 
    "enum"
  ]
}

### story_mode_common.story_mode_constants.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### story_mode_common.story_mode_constants.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### story_mode_common.story_mode_constants.AwarenessState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NOT_SPOTTED", 
    "SPOTTED", 
    "SPOTTING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.story_mode_constants.BATTLES_LIMIT_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.ConstInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_const_type", 
    "_extra_attrs", 
    "_isEligible", 
    "getExtraAttrs", 
    "inject"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.story_mode_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.story_mode_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.story_mode_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.story_mode_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.story_mode_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "story_mode_common.story_mode_constants.ConstInjector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "personality"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/constants_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### story_mode_common.story_mode_constants.DEFAULT_BATTLES_LIMIT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode_common.story_mode_constants.DEFAULT_SPAWN_GROUP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode_common.story_mode_constants.DISABLE_REGULAR_OPERATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.DISTRACTION_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.EQUIPMENT_STAGES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ACTIVATING", 
    "DEACTIVATING", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.EQUIPMENT_STAGES", 
    "constants_utils.ConstInjector"
  ]
}

### story_mode_common.story_mode_constants.EXTENSION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.EventMissionSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "DEFAULT", 
    "WITH_UNLOCK_MISSION", 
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

### story_mode_common.story_mode_constants.LOGGER_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.LONG_INT_HALF_SHIFT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode_common.story_mode_constants.MM_STORY_MODE_STATS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "AVG_WAIT_TIME_KEY", 
    "BATTLES_COUNT_KEY", 
    "PLAYERS_COUNT_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### story_mode_common.story_mode_constants.MM_STORY_MODE_STATS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.MissionId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### story_mode_common.story_mode_constants.MissionLockCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "BATTLES_COUNT", 
    "BY_MISSION", 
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

### story_mode_common.story_mode_constants.MissionType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### story_mode_common.story_mode_constants.MissionsDifficulty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "HARD", 
    "NORMAL", 
    "UNDEFINED", 
    "VERY_HARD", 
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

### story_mode_common.story_mode_constants.PLAYER_TEAM

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### story_mode_common.story_mode_constants.PRIORITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.story_mode_constants.PROGRESS_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.RECON_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.SCC_AIRSTRIKE_ABILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.SCC_AIRSTRIKE_ABILITY_HARD

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.SM_CONGRATULATIONS_MESSAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.STORY_MODE_AB_FEATURE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.STORY_MODE_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### story_mode_common.story_mode_constants.TaskId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ONE", 
    "THREE", 
    "TWO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### story_mode_common.story_mode_constants.VEHICLE_BUNKER_TURRET_TAG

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

- story_mode_common.story_mode_constants.AwarenessState — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants.ConstInjector — DECLARES_METHOD → story_mode_common.story_mode_constants.ConstInjector._isEligible (Runtime class dictionary)
- story_mode_common.story_mode_constants.ConstInjector — DECLARES_METHOD → story_mode_common.story_mode_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- story_mode_common.story_mode_constants.ConstInjector — DECLARES_METHOD → story_mode_common.story_mode_constants.ConstInjector.inject (Runtime class dictionary)
- story_mode_common.story_mode_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.story_mode_constants.EQUIPMENT_STAGES — INHERITS → constants.EQUIPMENT_STAGES (Runtime class __bases__)
- story_mode_common.story_mode_constants.EQUIPMENT_STAGES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- story_mode_common.story_mode_constants.EventMissionSelector — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.EventMissionSelector — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MM_STORY_MODE_STATS — INHERITS → __builtin__.object (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionLockCondition — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionLockCondition — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionType — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionType — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionsDifficulty — INHERITS → __builtin__.str (Runtime class __bases__)
- story_mode_common.story_mode_constants.MissionsDifficulty — INHERITS → enum.Enum (Runtime class __bases__)
- story_mode_common.story_mode_constants.PRIORITY — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants.TaskId — INHERITS → enum.IntEnum (Runtime class __bases__)
- story_mode_common.story_mode_constants — IMPORTS → constants (Runtime module namespace reference)
- story_mode_common.story_mode_constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:13:30Z | runtime_introspection | Read-only REPL inventory: 35 symbols and 21 relationships.
