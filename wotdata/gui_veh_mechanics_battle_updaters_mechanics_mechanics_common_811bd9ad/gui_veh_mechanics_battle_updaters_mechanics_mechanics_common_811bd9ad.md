# gui.veh_mechanics.battle.updaters.mechanics.mechanics_common runtime API

- Module: gui.veh_mechanics.battle.updaters.mechanics.mechanics_common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:26Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "ContainersListener", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "VehicleMechanicUpdater", 
    "VehiclesTrackingWatcher", 
    "ViewUpdater", 
    "absolute_import", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "onMechanicComponentCatching", 
    "onMechanicComponentReleasing", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_interfaces.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater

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

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater", 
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

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater", 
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

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_mixins.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehiclesTrackingWatcher"
    ], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/vehicles_tracking/tracking_wrappers.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "destroy", 
    "view"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/updaters_common.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.IVehicleMechanicsTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehicleMechanicUpdater — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.VehiclesTrackingWatcher — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common.ViewUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.mechanics_common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:26Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 25 relationships.
