# comp7_light_constants runtime API

- Module: comp7_light_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:37Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### comp7_light_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "BATTLE_MODE_VEH_TAGS_EXCEPT_COMP7_LIGHT", 
    "CLIENT_UNIT_CMD", 
    "COMP7_LIGHT_INBATTLE_CONFIGS", 
    "Configs", 
    "ConstInjector", 
    "GameSeasonType", 
    "INVITATION_TYPE", 
    "PREBATTLE_TYPE", 
    "ROSTER_TYPE", 
    "UNIT_MGR_FLAGS", 
    "UnitBase", 
    "absolute_import", 
    "constants", 
    "enum"
  ]
}

### comp7_light_constants.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.CLIENT_UNIT_CMD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "SET_COMP7_LIGHT_SQUAD_SIZE", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.CLIENT_UNIT_CMD", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.Configs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7_light_constants.ConstInjector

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

### comp7_light_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light_constants.ConstInjector", 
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

### comp7_light_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light_constants.ConstInjector", 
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

### comp7_light_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light_constants.ConstInjector", 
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

### comp7_light_constants.GameSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.GameSeasonType", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.INVITATION_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.INVITATION_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.PREBATTLE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.PREBATTLE_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.ROSTER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT_ROSTER", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.ROSTER_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light_constants.UNIT_MGR_FLAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "UnitBase.UNIT_MGR_FLAGS", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light_constants.ARENA_GUI_TYPE — INHERITS → constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_light_constants.ARENA_GUI_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.CLIENT_UNIT_CMD — INHERITS → UnitBase.CLIENT_UNIT_CMD (Runtime class __bases__)
- comp7_light_constants.CLIENT_UNIT_CMD — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.Configs — INHERITS → enum.Enum (Runtime class __bases__)
- comp7_light_constants.ConstInjector — DECLARES_METHOD → comp7_light_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7_light_constants.ConstInjector — DECLARES_METHOD → comp7_light_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7_light_constants.ConstInjector — DECLARES_METHOD → comp7_light_constants.ConstInjector.inject (Runtime class dictionary)
- comp7_light_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light_constants.GameSeasonType — INHERITS → constants.GameSeasonType (Runtime class __bases__)
- comp7_light_constants.GameSeasonType — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.INVITATION_TYPE — INHERITS → constants.INVITATION_TYPE (Runtime class __bases__)
- comp7_light_constants.INVITATION_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.PREBATTLE_TYPE — INHERITS → constants.PREBATTLE_TYPE (Runtime class __bases__)
- comp7_light_constants.PREBATTLE_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.ROSTER_TYPE — INHERITS → UnitBase.ROSTER_TYPE (Runtime class __bases__)
- comp7_light_constants.ROSTER_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants.UNIT_MGR_FLAGS — INHERITS → UnitBase.UNIT_MGR_FLAGS (Runtime class __bases__)
- comp7_light_constants.UNIT_MGR_FLAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light_constants — IMPORTS → UnitBase (Runtime module namespace reference)
- comp7_light_constants — IMPORTS → constants (Runtime module namespace reference)
- comp7_light_constants — IMPORTS → enum (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:37Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 22 relationships.
