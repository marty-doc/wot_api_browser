# fun_random_common.fun_constants runtime API

- Module: fun_random_common.fun_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:26Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### fun_random_common.fun_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_GUI_TYPE", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_FUN", 
    "CLIENT_UNIT_CMD", 
    "ConstInjector", 
    "DEFAULT_ASSETS_PACK", 
    "DEFAULT_PRIORITY", 
    "DEFAULT_SETTINGS_KEY", 
    "FUN_EVENT_ID_KEY", 
    "FUN_GAME_PARAMS_KEY", 
    "FunEfficiencyParameter", 
    "FunEfficiencyParameterCount", 
    "FunPerformanceParameter", 
    "FunProgressionCondition", 
    "FunSubModeImpl", 
    "INVITATION_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "UNKNOWN_EVENT_ID", 
    "UNKNOWN_EVENT_NAME", 
    "UNKNOWN_WWISE_REMAPPING", 
    "UnitBase", 
    "absolute_import", 
    "constants"
  ]
}

### fun_random_common.fun_constants.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_BONUS_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANGE_FUN_EVENT_ID", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.ConstInjector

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

### fun_random_common.fun_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_constants.ConstInjector", 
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

### fun_random_common.fun_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_constants.ConstInjector", 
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

### fun_random_common.fun_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random_common.fun_constants.ConstInjector", 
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

### fun_random_common.fun_constants.DEFAULT_ASSETS_PACK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random_common.fun_constants.DEFAULT_PRIORITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random_common.fun_constants.DEFAULT_SETTINGS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random_common.fun_constants.FUN_EVENT_ID_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random_common.fun_constants.FUN_GAME_PARAMS_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random_common.fun_constants.FunEfficiencyParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "CAPTURE_POINTS", 
    "DAMAGE_ASSISTED", 
    "DAMAGE_BLOCKED_BY_ARMOR", 
    "DAMAGE_DEALT", 
    "DROPPED_CAPTURE_POINTS", 
    "KILLS", 
    "SPOTTED", 
    "STUN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_constants.FunEfficiencyParameterCount

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "MAX", 
    "MIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_constants.FunPerformanceParameter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "HIGH_RISK", 
    "MEDIUM_RISK", 
    "RECOMMENDED_GRAPHICS_PRESET", 
    "RENDER_PIPELINE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_constants.FunProgressionCondition

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "BATTLES", 
    "DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_constants.FunSubModeImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "DEFAULT", 
    "DEV_TEST", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random_common.fun_constants.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM_ROSTER", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.UNIT_MGR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random_common.fun_constants.UNKNOWN_EVENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### fun_random_common.fun_constants.UNKNOWN_EVENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random_common.fun_constants.UNKNOWN_WWISE_REMAPPING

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

- fun_random_common.fun_constants.ARENA_BONUS_TYPE — INHERITS → constants.ARENA_BONUS_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.ARENA_BONUS_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- fun_random_common.fun_constants.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.ConstInjector — DECLARES_METHOD → fun_random_common.fun_constants.ConstInjector._isEligible (Runtime class dictionary)
- fun_random_common.fun_constants.ConstInjector — DECLARES_METHOD → fun_random_common.fun_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- fun_random_common.fun_constants.ConstInjector — DECLARES_METHOD → fun_random_common.fun_constants.ConstInjector.inject (Runtime class dictionary)
- fun_random_common.fun_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.FunEfficiencyParameterCount — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.FunEfficiencyParameter — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.FunPerformanceParameter — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.FunProgressionCondition — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.FunSubModeImpl — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random_common.fun_constants.INVITATION_TYPE — INHERITS → constants.INVITATION_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.INVITATION_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.ROSTER_TYPE — INHERITS → UnitBase.ROSTER_TYPE (Runtime class __bases__)
- fun_random_common.fun_constants.ROSTER_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants.UNIT_MGR_FLAGS — INHERITS → UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- fun_random_common.fun_constants.UNIT_MGR_FLAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random_common.fun_constants — IMPORTS → UnitBase (Runtime module namespace reference)
- fun_random_common.fun_constants — IMPORTS → constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:26Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 23 relationships.
