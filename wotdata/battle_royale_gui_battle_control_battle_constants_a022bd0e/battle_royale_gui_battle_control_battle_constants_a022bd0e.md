# battle_royale.gui.battle_control.battle_constants runtime API

- Module: battle_royale.gui.battle_control.battle_constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:48:57Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### battle_royale.gui.battle_control.battle_constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 2, 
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
  "owner_class": "battle_royale.gui.battle_control.battle_constants.BrTimerViewState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/battle_control/battle_constants.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.battle_control.battle_constants.TIMER_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 3, 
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

- 2026-12-17T11:48:57Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
