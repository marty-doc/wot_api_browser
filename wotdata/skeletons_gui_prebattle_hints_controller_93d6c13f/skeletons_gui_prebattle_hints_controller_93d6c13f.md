# skeletons.gui.prebattle_hints.controller runtime API

- Module: skeletons.gui.prebattle_hints.controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:04Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### skeletons.gui.prebattle_hints.controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 7, 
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
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.hasHintToShow

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsControlStrategy"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.isEnabledForCurrentBattleSession

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.onShowHintsWindowSuccess

- Kind: method
- Signature: (self, hint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
}

### skeletons.gui.prebattle_hints.controller.IPrebattleHintsController.removeControlStrategy

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.prebattle_hints.controller.IPrebattleHintsController"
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

- 2026-12-13T12:36:04Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
