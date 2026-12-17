# skeletons.gui.battle_hints.newbie_battle_hints_controller runtime API

- Module: skeletons.gui.battle_hints.newbie_battle_hints_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:23Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### skeletons.gui.battle_hints.newbie_battle_hints_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INewbieBattleHintsController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fini", 
    "getDisplayCount", 
    "isEnabled", 
    "isUserSettingEnabled", 
    "resetHistory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.getDisplayCount

- Kind: method
- Signature: (self, uniqueName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "uniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isUserSettingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.resetHistory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_hints/newbie_battle_hints_controller.py", 
    "first_line": 23, 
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

- skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.fini (Runtime class dictionary)
- skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.getDisplayCount (Runtime class dictionary)
- skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isEnabled (Runtime class dictionary)
- skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.isUserSettingEnabled (Runtime class dictionary)
- skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — DECLARES_METHOD → skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController.resetHistory (Runtime class dictionary)
- skeletons.gui.battle_hints.newbie_battle_hints_controller.INewbieBattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_hints.newbie_battle_hints_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:23Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
