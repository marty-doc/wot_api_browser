# comp7.gui.comp7_constants runtime API

- Module: comp7.gui.comp7_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:53:49Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### comp7.gui.comp7_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "COMP7_ENTRY_POINT_ALIAS", 
    "COMP7_HANGAR_ALIAS", 
    "COMP7_HANGAR_ALIASES", 
    "ConstInjector", 
    "FUNCTIONAL_FLAG", 
    "INFO_PAGE_OLS", 
    "INFO_PAGE_WCI", 
    "PREBATTLE_ACTION_NAME", 
    "REQUEST_TYPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "m_constants", 
    "settings"
  ]
}

### comp7.gui.comp7_constants.COMP7_ENTRY_POINT_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.comp7_constants.COMP7_HANGAR_ALIAS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.comp7_constants.COMP7_HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.comp7_constants.ConstInjector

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

### comp7.gui.comp7_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.comp7_constants.ConstInjector", 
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

### comp7.gui.comp7_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.comp7_constants.ConstInjector", 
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

### comp7.gui.comp7_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.comp7_constants.ConstInjector", 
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

### comp7.gui.comp7_constants.FUNCTIONAL_FLAG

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
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.comp7_constants.INFO_PAGE_OLS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.comp7_constants.INFO_PAGE_WCI

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.comp7_constants.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7", 
    "COMP7_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.comp7_constants.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.REQUEST_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.comp7_constants.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7.gui.comp7_constants.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "COMP7", 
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

- comp7.gui.comp7_constants.COMP7_HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.comp7_constants.ConstInjector — DECLARES_METHOD → comp7.gui.comp7_constants.ConstInjector._isEligible (Runtime class dictionary)
- comp7.gui.comp7_constants.ConstInjector — DECLARES_METHOD → comp7.gui.comp7_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- comp7.gui.comp7_constants.ConstInjector — DECLARES_METHOD → comp7.gui.comp7_constants.ConstInjector.inject (Runtime class dictionary)
- comp7.gui.comp7_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.comp7_constants.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.comp7_constants.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- comp7.gui.comp7_constants.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.comp7_constants.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7.gui.comp7_constants.REQUEST_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.comp7_constants.REQUEST_TYPE — INHERITS → gui.prb_control.settings.REQUEST_TYPE (Runtime class __bases__)
- comp7.gui.comp7_constants.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.comp7_constants.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- comp7.gui.comp7_constants.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.comp7_constants.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7.gui.comp7_constants — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- comp7.gui.comp7_constants — IMPORTS → messenger.m_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:53:49Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 17 relationships.
