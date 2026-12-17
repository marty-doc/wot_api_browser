# gui.prb_control.entities.mapbox.squad.action_handler runtime API

- Module: gui.prb_control.entities.mapbox.squad.action_handler
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:27:26Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.mapbox.squad.action_handler

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BalancedSquadActionsHandler", 
    "MapboxSquadActionsHandler"
  ]
}

### gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isSquadHavePlayersInBattle", 
    "_validateUnitState"
  ], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler"
  ]
}

### gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle

- Kind: method
- Signature: (slotPlayer, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "slotPlayer", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/random/squad/actions_handler.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._validateUnitState

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.prb_control.entities.mapbox.squad.action_handler.MapboxSquadActionsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._isSquadHavePlayersInBattle (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler — DECLARES_METHOD → gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler._validateUnitState (Runtime class dictionary)
- gui.prb_control.entities.mapbox.squad.action_handler.BalancedSquadActionsHandler — INHERITS → gui.prb_control.entities.random.squad.actions_handler.RandomSquadActionsHandler (Runtime class __bases__)
- gui.prb_control.entities.mapbox.squad.action_handler.MapboxSquadActionsHandler — INHERITS → gui.prb_control.entities.random.squad.actions_handler.BalancedSquadActionsHandler (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:27:26Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
