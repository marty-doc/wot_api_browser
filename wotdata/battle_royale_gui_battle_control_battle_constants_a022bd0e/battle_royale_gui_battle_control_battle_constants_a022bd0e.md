# battle_royale.gui.battle_control.battle_constants runtime API

- Module: battle_royale.gui.battle_control.battle_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:36Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.battle_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BrTimerViewState", 
    "TIMER_VIEW_STATE", 
    "ZONE_STATE", 
    "absolute_import"
  ]
}

### battle_royale.gui.battle_control.battle_constants.BrTimerViewState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DAMAGING", 
    "fromZone"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.TIMER_VIEW_STATE"
  ]
}

### battle_royale.gui.battle_control.battle_constants.BrTimerViewState.fromZone

- Kind: method
- Signature: (state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.battle_control.battle_constants.BrTimerViewState"
}

### battle_royale.gui.battle_control.battle_constants.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CRITICAL", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.battle_control.battle_constants.ZONE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "CRITICAL", 
    "SAVE", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.battle_control.battle_constants.BrTimerViewState — DECLARES_METHOD → battle_royale.gui.battle_control.battle_constants.BrTimerViewState.fromZone (Runtime class dictionary)
- battle_royale.gui.battle_control.battle_constants.BrTimerViewState — INHERITS → gui.battle_control.battle_constants.TIMER_VIEW_STATE (Runtime class __bases__)
- battle_royale.gui.battle_control.battle_constants.TIMER_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.battle_control.battle_constants.ZONE_STATE — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:50Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
