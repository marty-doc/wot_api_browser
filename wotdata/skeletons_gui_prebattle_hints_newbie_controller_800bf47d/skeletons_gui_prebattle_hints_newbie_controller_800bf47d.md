# skeletons.gui.prebattle_hints.newbie_controller runtime API

- Module: skeletons.gui.prebattle_hints.newbie_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:30Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### skeletons.gui.prebattle_hints.newbie_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "INewbiePrebattleHintsController", 
    "IPrebattleHintsControlStrategy", 
    "absolute_import"
  ]
}

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "fini", 
    "isEnabled", 
    "onConfirmationWindowShown"
  ], 
  "bases": [
    "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
  ]
}

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/newbie_controller.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getHintToShow", 
    "hasHintToShow", 
    "onShowHintsWindowSuccess"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.getHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.hasHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 45, 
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

- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.fini (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.isEnabled (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController.onConfirmationWindowShown (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.INewbiePrebattleHintsController — INHERITS → skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy (Runtime class __bases__)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.getHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.hasHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)
- skeletons.gui.prebattle_hints.newbie_controller.IPrebattleHintsControlStrategy — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:30Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 8 relationships.
