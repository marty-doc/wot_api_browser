# gui.battle_control.controllers.vehicle_passenger runtime API

- Module: gui.battle_control.controllers.vehicle_passenger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:13Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicle_passenger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "IVehiclePassengerController", 
    "VehiclePassengerController", 
    "VehiclePassengerInfoWatcher", 
    "absolute_import", 
    "createVehiclePassengerController", 
    "hasVehiclePassengerCtrl", 
    "passenger_ctrl", 
    "passenger_interfaces", 
    "passenger_mixins", 
    "passenger_wrappers", 
    "typing"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "currentVehicleID", 
    "isCurrentPlayerVehicle", 
    "isCurrentVehicleAlive", 
    "isCurrentVehicleFPV", 
    "onVehiclePassengerUpdate", 
    "onVehiclePassengerUpdating", 
    "playerVehicleID", 
    "setPlayerVehicle"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.currentVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentPlayerVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.playerVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_VehiclePassengerController__eManager", 
    "_VehiclePassengerController__isCurrentVehicleAlive", 
    "_VehiclePassengerController__isCurrentVehicleFPV", 
    "_VehiclePassengerController__latePassengerUpdate", 
    "_VehiclePassengerController__onVehicleStateUpdated", 
    "_VehiclePassengerController__playerVehicleID", 
    "_VehiclePassengerController__updateCurrentVehicleInfo", 
    "_VehiclePassengerController__updateVehiclePassengerInfo", 
    "_VehiclePassengerController__vehStateCtrl", 
    "_getCurrentVehicle", 
    "currentVehicleID", 
    "getControllerID", 
    "isCurrentPlayerVehicle", 
    "isCurrentVehicleAlive", 
    "isCurrentVehicleFPV", 
    "onVehiclePassengerUpdate", 
    "onVehiclePassengerUpdating", 
    "playerVehicleID", 
    "setPlayerVehicle", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__latePassengerUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__onVehicleStateUpdated

- Kind: method
- Signature: (self, stateID, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateCurrentVehicleInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateVehiclePassengerInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._getCurrentVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.currentVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentPlayerVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.playerVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclePassengerCtrl", 
    "getVehiclePassengerCurrentVehicleID", 
    "startVehiclePassengerLateListening", 
    "startVehiclePassengerListening", 
    "stopVehiclePassengerListening"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

### gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher"
}

### gui.battle_control.controllers.vehicle_passenger.createVehiclePassengerController

- Kind: function
- Signature: (vehStateCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.vehicle_passenger.hasVehiclePassengerCtrl

- Kind: function
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)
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

- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.IVehiclePassengerController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__latePassengerUpdate (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__onVehicleStateUpdated (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateCurrentVehicleInfo (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._VehiclePassengerController__updateVehiclePassengerInfo (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController._getCurrentVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerController — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.VehiclePassengerInfoWatcher — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger — IMPORTS → gui.battle_control.controllers.vehicle_passenger.passenger_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger — IMPORTS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger — IMPORTS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger — IMPORTS → gui.battle_control.controllers.vehicle_passenger.passenger_wrappers (Runtime module namespace reference)
- gui.battle_control.controllers.vehicle_passenger — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:13Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 33 relationships.
