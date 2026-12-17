# gui.game_control.rts_battles_controller runtime API

- Module: gui.game_control.rts_battles_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:08:50Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### gui.game_control.rts_battles_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IRTSBattlesController", 
    "RTSBattlesController", 
    "absolute_import"
  ]
}

### gui.game_control.rts_battles_controller.IRTSBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.game_control.rts_battles_controller.IRTSBattlesController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.rts_battles_controller.IRTSBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.game_control.rts_battles_controller.RTSBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isVisible"
  ], 
  "bases": [
    "skeletons.gui.game_control.IRTSBattlesController"
  ]
}

### gui.game_control.rts_battles_controller.RTSBattlesController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.game_control.rts_battles_controller.RTSBattlesController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/rts_battles_controller.py", 
    "first_line": 9, 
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

- gui.game_control.rts_battles_controller.IRTSBattlesController — DECLARES_METHOD → gui.game_control.rts_battles_controller.IRTSBattlesController.isVisible (Runtime class dictionary)
- gui.game_control.rts_battles_controller.IRTSBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.rts_battles_controller.RTSBattlesController — DECLARES_METHOD → gui.game_control.rts_battles_controller.RTSBattlesController.isVisible (Runtime class dictionary)
- gui.game_control.rts_battles_controller.RTSBattlesController — INHERITS → skeletons.gui.game_control.IRTSBattlesController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:08:50Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 4 relationships.
