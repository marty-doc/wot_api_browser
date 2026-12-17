# skeletons.gui.prebattle_hints.controller runtime API

- Module: skeletons.gui.prebattle_hints.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:12:30Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### skeletons.gui.prebattle_hints.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IPrebattleHintsControlStrategy", 
    "IPrebattleHintsController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy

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

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy", 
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

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy", 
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

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy", 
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

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "addControlStrategy", 
    "fini", 
    "isEnabled", 
    "isEnabledForCurrentBattleSession", 
    "onShowHintsWindowSuccess", 
    "removeControlStrategy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy

- Kind: method
- Signature: (self, arenaBonusType, strategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "arenaBonusType", 
      "strategy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaBonusType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/prebattle_hints/controller.py", 
    "first_line": 27, 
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

- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.getHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.addControlStrategy (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.fini (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController — DECLARES_METHOD → skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy (Runtime class dictionary)
- skeletons.gui.prebattle_hints.controller.IPrebattleHintsController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.prebattle_hints.controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:12:30Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
