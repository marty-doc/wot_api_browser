# comp7_light.gui.comp7_light_constants runtime API

- Module: comp7_light.gui.comp7_light_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:48Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### comp7_light.gui.comp7_light_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "COMP7_HANGAR_ALIAS", 
    "COMP7_LIGHT_ENTRY_POINT_ALIAS", 
    "COMP7_LIGHT_HANGAR_ALIASES", 
    "ConstInjector", 
    "FUNCTIONAL_FLAG", 
    "PREBATTLE_ACTION_NAME", 
    "SCH_CLIENT_MSG_TYPE", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "m_constants", 
    "settings"
  ]
}

### comp7_light.gui.comp7_light_constants.COMP7_HANGAR_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.comp7_light_constants.COMP7_LIGHT_ENTRY_POINT_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.comp7_light_constants.COMP7_LIGHT_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_LIGHT_BATTLE_RESULTS", 
    "COMP7_LIGHT_LOBBY_HANGAR", 
    "COMP7_LIGHT_PRIME_TIME_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.comp7_light_constants.ConstInjector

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

### comp7_light.gui.comp7_light_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.comp7_light_constants.ConstInjector", 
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

### comp7_light.gui.comp7_light_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.comp7_light_constants.ConstInjector", 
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

### comp7_light.gui.comp7_light_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.comp7_light_constants.ConstInjector", 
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

### comp7_light.gui.comp7_light_constants.FUNCTIONAL_FLAG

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
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.comp7_light_constants.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.comp7_light_constants.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.comp7_light_constants.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- comp7_light.gui.comp7_light_constants.COMP7_LIGHT_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.ConstInjector — DECLARES_METHOD → comp7_light.gui.comp7_light_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7_light.gui.comp7_light_constants.ConstInjector — DECLARES_METHOD → comp7_light.gui.comp7_light_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7_light.gui.comp7_light_constants.ConstInjector — DECLARES_METHOD → comp7_light.gui.comp7_light_constants.ConstInjector.inject (Runtime class dictionary)
- comp7_light.gui.comp7_light_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.comp7_light_constants — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- comp7_light.gui.comp7_light_constants — IMPORTS → messenger.m_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:48Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 15 relationships.
