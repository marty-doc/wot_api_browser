# grinch.gui.grinch_gui_constants runtime API

- Module: grinch.gui.grinch_gui_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:11Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### grinch.gui.grinch_gui_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ABILITY_COMMANDS", 
    "BATTLE_RESULTS_KEYS", 
    "BIG_PRESENT_CARRIER_ENTRY", 
    "CONDITION_ICON", 
    "CONTAINER_NAME", 
    "CommandMapping", 
    "ConstInjector", 
    "FUNCTIONAL_FLAG", 
    "GRINCH_LOCK_SOURCE_NAME", 
    "PREBATTLE_ACTION_NAME", 
    "SCH_CLIENT_MSG_TYPE", 
    "SELECTOR_BATTLE_TYPES", 
    "TRANSFORM_FLAG", 
    "VIEW_ALIAS", 
    "absolute_import", 
    "cond_formatters", 
    "m_constants", 
    "settings", 
    "views"
  ]
}

### grinch.gui.grinch_gui_constants.BIG_PRESENT_CARRIER_ENTRY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONTAINER", 
    "SYMBOL", 
    "TRANSFORM_PROPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.grinch_gui_constants.CONDITION_ICON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

### grinch.gui.grinch_gui_constants.CONTAINER_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALIVE_VEHICLES", 
    "DEAD_VEHICLES", 
    "EQUIPMENTS", 
    "FLAGS", 
    "HQS", 
    "ICONS", 
    "PERSONAL", 
    "PROTECTION_ZONE", 
    "TEAM_POINTS", 
    "ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.grinch_gui_constants.ConstInjector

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

### grinch.gui.grinch_gui_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.grinch_gui_constants.ConstInjector", 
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

### grinch.gui.grinch_gui_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.grinch_gui_constants.ConstInjector", 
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

### grinch.gui.grinch_gui_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.grinch_gui_constants.ConstInjector", 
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

### grinch.gui.grinch_gui_constants.FUNCTIONAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "GRINCH", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.grinch_gui_constants.GRINCH_LOCK_SOURCE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH", 
    "GRINCH_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.grinch_gui_constants.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GRINCH", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.grinch_gui_constants.TRANSFORM_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "DEFAULT", 
    "FULL", 
    "NO_POSITION", 
    "NO_ROTATION", 
    "NO_SCALE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.grinch_gui_constants.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.Scaleform.daapi.settings.views.VIEW_ALIAS", 
    "constants_utils.ConstInjector"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- grinch.gui.grinch_gui_constants.BIG_PRESENT_CARRIER_ENTRY — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.CONTAINER_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.ConstInjector — DECLARES_METHOD → grinch.gui.grinch_gui_constants.ConstInjector._isEligible (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.ConstInjector — DECLARES_METHOD → grinch.gui.grinch_gui_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.ConstInjector — DECLARES_METHOD → grinch.gui.grinch_gui_constants.ConstInjector.inject (Runtime class dictionary)
- grinch.gui.grinch_gui_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.TRANSFORM_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.VIEW_ALIAS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.grinch_gui_constants.VIEW_ALIAS — INHERITS → gui.Scaleform.daapi.settings.views.VIEW_ALIAS (Runtime class __bases__)
- grinch.gui.grinch_gui_constants — IMPORTS → CommandMapping (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants — IMPORTS → gui.Scaleform.daapi.settings.views (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants — IMPORTS → gui.server_events.cond_formatters (Runtime module namespace reference)
- grinch.gui.grinch_gui_constants — IMPORTS → messenger.m_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:11Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 22 relationships.
