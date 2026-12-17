# gui.battle_control.controllers.vehicle_passenger.passenger_interfaces runtime API

- Module: gui.battle_control.controllers.vehicle_passenger.passenger_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:38Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IBattleController", 
    "IVehiclePassengerController", 
    "IVehiclePassengerWatcher", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/interfaces.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.currentVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentPlayerVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleFPV

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.playerVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController"
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.setPlayerVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehiclePassengerCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_interfaces.py", 
    "first_line": 14, 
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

- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.currentVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentPlayerVehicle (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleAlive (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.isCurrentVehicleFPV (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController.playerVehicleID (Runtime property descriptor)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicle_passenger.passenger_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:38Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 14 relationships.
