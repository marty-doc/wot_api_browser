# last_stand.skeletons.ls_vehicle_selection_controller runtime API

- Module: last_stand.skeletons.ls_vehicle_selection_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:45Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### last_stand.skeletons.ls_vehicle_selection_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IGameController", 
    "ILSVehicleSelectionController", 
    "absolute_import"
  ]
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "fini", 
    "init", 
    "onAccountBecomeNonPlayer", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onConnected", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
    "onServerReplayEntering", 
    "onServerReplayExiting"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onAccountBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onConnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onLobbyInited

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onServerReplayEntering

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onServerReplayExiting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.IGameController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "activate", 
    "deactivate", 
    "selectModeVehicle", 
    "selectVehicle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectModeVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

### last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectVehicle

- Kind: method
- Signature: (self, vehInvID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.fini (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.init (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onAccountBecomeNonPlayer (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onAccountBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onConnected (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onDisconnected (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onLobbyInited (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onLobbyStarted (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onServerReplayEntering (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.IGameController.onServerReplayExiting (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.IGameController — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.activate (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.deactivate (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectModeVehicle (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController — DECLARES_METHOD → last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController.selectVehicle (Runtime class dictionary)
- last_stand.skeletons.ls_vehicle_selection_controller.ILSVehicleSelectionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:45Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 17 relationships.
