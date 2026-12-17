# fun_random.gui.fun_gui_constants runtime API

- Module: fun_random.gui.fun_gui_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:02:30Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### fun_random.gui.fun_gui_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "ACCOUNT_SUBMODE_DEFAULT_SETTINGS", 
    "ATTR_NAME", 
    "AccountSettingsConstants", 
    "CONST_CONTAINER", 
    "ConstInjector", 
    "FUNCTIONAL_FLAG", 
    "FunRandomTooltipConstants", 
    "LUI_RULES", 
    "PRB_REQ_TYPE_ATTR_NAME", 
    "PREBATTLE_ACTION_NAME", 
    "REQUEST_TYPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SELECTOR_BATTLE_TYPES", 
    "VEHICLE_TAGS", 
    "Vehicle", 
    "_LUI_RULES", 
    "_LUI_RULE_ENTRY_POINT", 
    "_LUI_RULE_NOTIFICATIONS", 
    "absolute_import", 
    "initFunRandomLimitedUIIds", 
    "m_constants", 
    "settings"
  ]
}

### fun_random.gui.fun_gui_constants.ATTR_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.fun_gui_constants.AccountSettingsConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM_ACCOUNT_SETTINGS", 
    "FUN_RANDOM_INFO_PAGE_SHOWN", 
    "FUN_RANDOM_SEEN_TRIGGERS_COMPLETION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.fun_gui_constants.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.fun_gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.CONST_CONTAINER", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### fun_random.gui.fun_gui_constants.ConstInjector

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

### fun_random.gui.fun_gui_constants.ConstInjector._isEligible

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.ConstInjector", 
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

### fun_random.gui.fun_gui_constants.ConstInjector.getExtraAttrs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.ConstInjector", 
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

### fun_random.gui.fun_gui_constants.ConstInjector.inject

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_gui_constants.ConstInjector", 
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

### fun_random.gui.fun_gui_constants.FUNCTIONAL_FLAG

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
    "gui.prb_control.settings.FUNCTIONAL_FLAG", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.fun_gui_constants.FunRandomTooltipConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM_CALENDAR_DAY", 
    "FUN_RANDOM_MODE_SELECTOR_CALENDAR_DAY", 
    "FUN_RANDOM_REWARDS", 
    "LOBBY_TOOLTIPS_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.fun_gui_constants.PRB_REQ_TYPE_ATTR_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FUN_RANDOM", 
    "FUN_RANDOM_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.fun_gui_constants.REQUEST_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CHANGE_FUN_SUB_MODE", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.REQUEST_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.fun_gui_constants.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.fun_gui_constants.VEHICLE_TAGS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "FUN_RANDOM", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.shared.gui_items.Vehicle.VEHICLE_TAGS", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.fun_gui_constants._LUI_RULE_ENTRY_POINT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.fun_gui_constants._LUI_RULE_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.fun_gui_constants.initFunRandomLimitedUIIds

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "fun_random/scripts/client/fun_random/gui/fun_gui_constants.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- fun_random.gui.fun_gui_constants.AccountSettingsConstants — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.fun_gui_constants.CONST_CONTAINER.ALL (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.fun_gui_constants.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.fun_gui_constants.CONST_CONTAINER.getIterator (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.fun_gui_constants.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasKey (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER — DECLARES_METHOD → fun_random.gui.fun_gui_constants.CONST_CONTAINER.hasValue (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.ConstInjector — DECLARES_METHOD → fun_random.gui.fun_gui_constants.ConstInjector._isEligible (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.ConstInjector — DECLARES_METHOD → fun_random.gui.fun_gui_constants.ConstInjector.getExtraAttrs (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.ConstInjector — DECLARES_METHOD → fun_random.gui.fun_gui_constants.ConstInjector.inject (Runtime class dictionary)
- fun_random.gui.fun_gui_constants.ConstInjector — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.FUNCTIONAL_FLAG — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.FUNCTIONAL_FLAG — INHERITS → gui.prb_control.settings.FUNCTIONAL_FLAG (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.FunRandomTooltipConstants — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.PREBATTLE_ACTION_NAME — INHERITS → gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.REQUEST_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.REQUEST_TYPE — INHERITS → gui.prb_control.settings.REQUEST_TYPE (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.SELECTOR_BATTLE_TYPES — INHERITS → gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.VEHICLE_TAGS — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.fun_gui_constants.VEHICLE_TAGS — INHERITS → gui.shared.gui_items.Vehicle.VEHICLE_TAGS (Runtime class __bases__)
- fun_random.gui.fun_gui_constants — IMPORTS → gui.prb_control.settings (Runtime module namespace reference)
- fun_random.gui.fun_gui_constants — IMPORTS → gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- fun_random.gui.fun_gui_constants — IMPORTS → messenger.m_constants (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:02:30Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 28 relationships.
