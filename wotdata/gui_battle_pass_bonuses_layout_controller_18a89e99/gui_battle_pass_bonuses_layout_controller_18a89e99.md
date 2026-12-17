# gui.battle_pass.bonuses_layout_controller runtime API

- Module: gui.battle_pass.bonuses_layout_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:59Z
- Symbols: 21
- Resources: 0

## Runtime symbols

### gui.battle_pass.bonuses_layout_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BonusesHelper", 
    "BonusesLayoutConsts", 
    "BonusesLayoutController", 
    "ResMgr", 
    "_DEFAULT_BIG_ICON", 
    "_DEFAULT_VISIBILITY", 
    "_LEAST_PRIORITY_VALUE", 
    "_PRIORITY_CONFIG_FILE", 
    "_xml", 
    "absolute_import", 
    "typing", 
    "viewitems"
  ]
}

### gui.battle_pass.bonuses_layout_controller.BonusesHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_BonusesHelper__getSubType", 
    "_BonusesHelper__getValue", 
    "_BonusesHelper__selectGetter", 
    "getParameter", 
    "getTextStrings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getSubType

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getValue

- Kind: method
- Signature: (cls, bonus, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__selectGetter

- Kind: method
- Signature: (bonus, getters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonus", 
      "getters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesHelper.getParameter

- Kind: method
- Signature: (cls, bonus, source, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "source", 
      "parameter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesHelper.getTextStrings

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesHelper", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/battle_pass_bonuses_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BIG_ICON_KEY", 
    "BOOL_VALUES", 
    "ID_KEY", 
    "INT_VALUES", 
    "LEVEL_KEY", 
    "MAIN_KEYS", 
    "OVERRIDE_KEY", 
    "PRIORITY_KEY", 
    "RARITY", 
    "VISIBILITY_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_BonusesLayoutController__loadLayout", 
    "_BonusesLayoutController__parseOverride", 
    "_BonusesLayoutController__parseSection", 
    "getBigIcon", 
    "getIsVisible", 
    "getPriority", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__loadLayout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/bonuses_layout_controller.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseOverride

- Kind: method
- Signature: (cls, storage, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "storage", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/bonuses_layout_controller.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseSection

- Kind: method
- Signature: (cls, storage, name, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "storage", 
      "name", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/bonuses_layout_controller.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getBigIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/bonuses_layout_controller.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getIsVisible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/bonuses_layout_controller.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getPriority

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_pass/bonuses_layout_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_pass.bonuses_layout_controller.BonusesLayoutController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_pass/bonuses_layout_controller.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_pass.bonuses_layout_controller._DEFAULT_BIG_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.bonuses_layout_controller._DEFAULT_VISIBILITY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.battle_pass.bonuses_layout_controller._LEAST_PRIORITY_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_pass.bonuses_layout_controller._PRIORITY_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_pass.bonuses_layout_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.battle_pass.bonuses_layout_controller.BonusesHelper — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getSubType (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__getValue (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesHelper._BonusesHelper__selectGetter (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesHelper.getParameter (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesHelper.getTextStrings (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__loadLayout (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseOverride (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesLayoutController._BonusesLayoutController__parseSection (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getBigIcon (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getIsVisible (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.getPriority (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — DECLARES_METHOD → gui.battle_pass.bonuses_layout_controller.BonusesLayoutController.init (Runtime class dictionary)
- gui.battle_pass.bonuses_layout_controller.BonusesLayoutController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_pass.bonuses_layout_controller — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.battle_pass.bonuses_layout_controller — IMPORTS → items._xml (Runtime module namespace reference)
- gui.battle_pass.bonuses_layout_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:59Z | runtime_introspection | Read-only REPL inventory: 21 symbols and 18 relationships.
