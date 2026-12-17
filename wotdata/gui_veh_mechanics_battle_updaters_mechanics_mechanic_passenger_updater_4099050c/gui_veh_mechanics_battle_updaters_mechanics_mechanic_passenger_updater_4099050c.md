# gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater runtime API

- Module: gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:25Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IMechanicPassengerView", 
    "VehicleMechanicPassengerUpdater", 
    "VehicleMechanicUpdater", 
    "VehiclePassengerInfoWatcher", 
    "absolute_import", 
    "eventHandler", 
    "hasVehiclePassengerCtrl", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "setVisibleForPassenger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView.setVisibleForPassenger

- Kind: method
- Signature: (self, visibleForPassenger)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "visibleForPassenger"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleMechanicPassengerUpdater__getVisibleByPassenger", 
    "_VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate", 
    "_VehicleMechanicPassengerUpdater__updateMechanicView", 
    "finalize", 
    "initialize", 
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater", 
    "gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanic_passenger_updater.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "finalize", 
    "initialize"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanics_common.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/mechanics_common.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_mixins.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.stopVehiclePassengerListening

- Kind: method
- Signature: (passengerInfoWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "passengerInfoWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.eventHandler

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.hasVehiclePassengerCtrl

- Kind: function
- Signature: (ctrlName=passengerCtrl, defReturn=, abortAction=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "ctrlName", 
      "defReturn", 
      "abortAction"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "passengerCtrl", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicle_passenger/passenger_wrappers.py", 
    "first_line": 11, 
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

- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView.setVisibleForPassenger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.IMechanicPassengerView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__getVisibleByPassenger (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__onVehiclePassengerUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater._VehicleMechanicPassengerUpdater__updateMechanicView (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_mixins.VehiclePassengerInfoWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicPassengerUpdater — INHERITS → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehicleMechanicUpdater — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.getVehiclePassengerCurrentVehicleID (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerLateListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.startVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher.stopVehiclePassengerListening (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater.VehiclePassengerInfoWatcher — INHERITS → gui.battle_control.controllers.vehicle_passenger.passenger_interfaces.IVehiclePassengerWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanic_passenger_updater — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:25Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 24 relationships.
