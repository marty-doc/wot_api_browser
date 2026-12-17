# gui.battle_control.controllers.vehicles_tracking.tracking_interfaces runtime API

- Module: gui.battle_control.controllers.vehicles_tracking.tracking_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:40Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "IBattleController", 
    "IVehicleMechanicTrackers", 
    "IVehicleTrackers", 
    "IVehiclesTrackingController", 
    "IVehiclesTrackingWatcher", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController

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

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController", 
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

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController", 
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

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController", 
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

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "startCurrentMechanicsTracking", 
    "startMechanicsTracking", 
    "stopCurrentMechanicsTracking", 
    "stopMechanicsTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startCurrentMechanicsTracking

- Kind: method
- Signature: (self, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startMechanicsTracking

- Kind: method
- Signature: (self, vehicleID, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopCurrentMechanicsTracking

- Kind: method
- Signature: (self, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopMechanicsTracking

- Kind: method
- Signature: (self, vehicleID, mechanics, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "mechanics", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "startCurrentVehicleTracking", 
    "startVehicleTracking", 
    "stopCurrentVehicleTracking", 
    "stopVehicleTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startCurrentVehicleTracking

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startVehicleTracking

- Kind: method
- Signature: (self, vehicleID, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopCurrentVehicleTracking

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopVehicleTracking

- Kind: method
- Signature: (self, vehicleID, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "vehicleMechanicTrackers", 
    "vehicleTrackers"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleMechanicTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehiclesTrackingCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_interfaces.py", 
    "first_line": 54, 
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

- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IBattleController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.startMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopCurrentMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers.stopMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleMechanicTrackers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.startVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopCurrentVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers.stopVehicleTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehicleTrackers — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.tracking_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:40Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 20 relationships.
