# gui.battle_control.controllers.vehicles_tracking runtime API

- Module: gui.battle_control.controllers.vehicles_tracking
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:14Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.vehicles_tracking

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "IVehiclesTrackingController", 
    "VehiclesTrackingController", 
    "VehiclesTrackingWatcher", 
    "absolute_import", 
    "createVehiclesTrackingController", 
    "hasVehiclesTrackingCtrl", 
    "tracking_ctrl", 
    "tracking_interfaces", 
    "tracking_mixins", 
    "tracking_wrappers", 
    "typing"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "vehicleMechanicTrackers", 
    "vehicleTrackers"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleMechanicTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehiclesTrackingController__onVehiclePassengerUpdate", 
    "getControllerID", 
    "startControl", 
    "stopControl", 
    "vehicleMechanicTrackers", 
    "vehicleTrackers"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.getControllerID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.startControl

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.stopControl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleMechanicTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleTrackers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehiclesTrackingCtrl", 
    "startCurrentVehicleMechanicsTracking", 
    "startVehicleMechanicsTracking", 
    "stopCurrentVehicleMechanicsTracking", 
    "stopVehicleMechanicsTracking"
  ], 
  "bases": [
    "gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher"
  ]
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

### gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher"
}

### gui.battle_control.controllers.vehicles_tracking.createVehiclesTrackingController

- Kind: function
- Signature: (vehiclePassengerCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_control.controllers.vehicles_tracking.hasVehiclesTrackingCtrl

- Kind: function
- Signature: (ctrlName=vehiclesTrackingCtrl, defReturn=, abortAction=)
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

- gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.IVehiclesTrackingController — INHERITS → gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController._VehiclesTrackingController__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleMechanicTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController — DECLARES_PROPERTY → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController.vehicleTrackers (Runtime property descriptor)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingController — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingController (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher — DECLARES_METHOD → gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- gui.battle_control.controllers.vehicles_tracking.VehiclesTrackingWatcher — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- gui.battle_control.controllers.vehicles_tracking — IMPORTS → gui.battle_control.controllers.vehicles_tracking.tracking_ctrl (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking — IMPORTS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking — IMPORTS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking — IMPORTS → gui.battle_control.controllers.vehicles_tracking.tracking_wrappers (Runtime module namespace reference)
- gui.battle_control.controllers.vehicles_tracking — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:43:14Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 21 relationships.
