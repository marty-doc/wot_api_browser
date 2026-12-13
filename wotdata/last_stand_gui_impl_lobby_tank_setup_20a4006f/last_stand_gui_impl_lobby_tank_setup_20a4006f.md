# last_stand.gui.impl.lobby.tank_setup runtime API

- Module: last_stand.gui.impl.lobby.tank_setup
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:16Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tank_setup

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "LSFittingTypes", 
    "LSTankSetupConstants", 
    "absolute_import", 
    "array_provider", 
    "backports", 
    "dialogs", 
    "interactor"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.LSFittingTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_EQUIPMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.tank_setup.LSTankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_CONSUMABLES"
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

- last_stand.gui.impl.lobby.tank_setup.LSFittingTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup.LSTankSetupConstants — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tank_setup — IMPORTS → last_stand.gui.impl.lobby.tank_setup.array_provider (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup — IMPORTS → last_stand.gui.impl.lobby.tank_setup.backports (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup — IMPORTS → last_stand.gui.impl.lobby.tank_setup.dialogs (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tank_setup — IMPORTS → last_stand.gui.impl.lobby.tank_setup.interactor (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:16Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 6 relationships.
