# skeletons.gui.battle_hints.battle_hints_overlap_controller runtime API

- Module: skeletons.gui.battle_hints.battle_hints_overlap_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:59Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### skeletons.gui.battle_hints.battle_hints_overlap_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IBattleHintsOverlapController", 
    "absolute_import", 
    "typing"
  ]
}

### skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "fini", 
    "hintHidden", 
    "hintShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

### skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

### skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintShown

- Kind: method
- Signature: (self, battleHint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — DECLARES_METHOD → skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.fini (Runtime class dictionary)
- skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — DECLARES_METHOD → skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintHidden (Runtime class dictionary)
- skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — DECLARES_METHOD → skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController.hintShown (Runtime class dictionary)
- skeletons.gui.battle_hints.battle_hints_overlap_controller.IBattleHintsOverlapController — INHERITS → __builtin__.object (Runtime class __bases__)
- skeletons.gui.battle_hints.battle_hints_overlap_controller — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:59Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 5 relationships.
