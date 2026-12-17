# comp7_common.comp7_constants runtime API

- Module: comp7_common.comp7_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:22Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### comp7_common.comp7_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7", 
    "BATTLE_PROGRESS_CATEGORY", 
    "CLIENT_UNIT_CMD", 
    "COMP7_INBATTLE_CONFIGS", 
    "Configs", 
    "ConstInjector", 
    "DEFAULT_ASSETS_PACK", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SETTINGS_KEY", 
    "GameSeasonType", 
    "INVITATION_TYPE", 
    "PREBATTLE_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "UNKNOWN_EVENT_ID", 
    "UNKNOWN_EVENT_NAME", 
    "UNKNOWN_WWISE_REMAPPING", 
    "UnitBase", 
    "absolute_import", 
    "constants", 
    "enum"
  ]
}

### comp7_common.comp7_constants.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_CUSTOMISATION_QUESTS", 
    "COMP7_WEEKLY_QUESTS", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SET_SQUAD_SIZE", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7_CONFIG", 
    "COMP7_RANKS_CONFIG", 
    "COMP7_REWARDS_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_common.comp7_constants.ConstInjector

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

### comp7_common.comp7_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common.comp7_constants.ConstInjector", 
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

### comp7_common.comp7_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common.comp7_constants.ConstInjector", 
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

### comp7_common.comp7_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_common.comp7_constants.ConstInjector", 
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

### comp7_common.comp7_constants.DEFAULT_ASSETS_PACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_common.comp7_constants.DEFAULT_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_common.comp7_constants.DEFAULT_SETTINGS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_common.comp7_constants.GameSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_ROSTER", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.UNIT_MGR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_common.comp7_constants.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7_common.comp7_constants.UNKNOWN_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_common.comp7_constants.UNKNOWN_WWISE_REMAPPING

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

- comp7_common.comp7_constants.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.BATTLE_PROGRESS_CATEGORY — INHERITS → constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- comp7_common.comp7_constants.BATTLE_PROGRESS_CATEGORY — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- comp7_common.comp7_constants.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_common.comp7_constants.ConstInjector — DECLARES_METHOD → comp7_common.comp7_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7_common.comp7_constants.ConstInjector — DECLARES_METHOD → comp7_common.comp7_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7_common.comp7_constants.ConstInjector — DECLARES_METHOD → comp7_common.comp7_constants.ConstInjector.inject (Runtime class dictionary)
- comp7_common.comp7_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_common.comp7_constants.GameSeasonType — INHERITS → constants.GameSeasonType (Runtime class __bases__)
- comp7_common.comp7_constants.GameSeasonType — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.INVITATION_TYPE — INHERITS → constants.INVITATION_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.INVITATION_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.ROSTER_TYPE — INHERITS → UnitBase.ROSTER_TYPE (Runtime class __bases__)
- comp7_common.comp7_constants.ROSTER_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants.UNIT_MGR_FLAGS — INHERITS → UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- comp7_common.comp7_constants.UNIT_MGR_FLAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_common.comp7_constants — IMPORTS → UnitBase (Runtime module namespace reference)
- comp7_common.comp7_constants — IMPORTS → constants (Runtime module namespace reference)
- comp7_common.comp7_constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:22Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 24 relationships.
