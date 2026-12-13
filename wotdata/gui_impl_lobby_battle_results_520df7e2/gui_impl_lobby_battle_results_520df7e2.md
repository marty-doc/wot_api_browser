# gui.impl.lobby.battle_results runtime API

- Module: gui.impl.lobby.battle_results
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:13Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "flag_view", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "missions_progress", 
    "random_battle_results_view", 
    "random_packers", 
    "sounds", 
    "states", 
    "submodel_presenters", 
    "tooltips_packers"
  ]
}

### gui.impl.lobby.battle_results.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.flag_view (Runtime module namespace reference)
- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.missions_progress (Runtime module namespace reference)
- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.random_battle_results_view (Runtime module namespace reference)
- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.random_packers (Runtime module namespace reference)
- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.sounds (Runtime module namespace reference)
- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.states (Runtime module namespace reference)
- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.submodel_presenters (Runtime module namespace reference)
- gui.impl.lobby.battle_results — IMPORTS → gui.impl.lobby.battle_results.tooltips_packers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:03Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 8 relationships.
