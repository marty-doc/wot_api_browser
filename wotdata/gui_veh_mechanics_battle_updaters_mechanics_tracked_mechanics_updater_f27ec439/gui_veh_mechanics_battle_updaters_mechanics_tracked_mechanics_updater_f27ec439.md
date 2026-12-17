# gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater runtime API

- Module: gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:27Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ContainersListener", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "IVehicleTrackedMechanicsView", 
    "VehicleTrackedMechanicsUpdater", 
    "VehiclesTrackingWatcher", 
    "ViewUpdater", 
    "absolute_import", 
    "eventHandler", 
    "typing"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener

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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic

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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "onTrackedMechanicsUpdate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate

- Kind: method
- Signature: (self, mechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanics"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "finalize", 
    "initialize", 
    "onMechanicComponentsUpdate"
  ], 
  "bases": [
    "gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater", 
    "events_containers.common.containers.listener.ContainersListener", 
    "gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "components"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_mechanics/battle/updaters/mechanics/tracked_mechanics_updater.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher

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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.getVehiclesTrackingCtrl

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopVehicleMechanicsTracking

- Kind: method
- Signature: (vehiclesTrackingWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater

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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater", 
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

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.view

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater"
}

### gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.eventHandler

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener.subscribeTo (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleMechanicsTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView.onTrackedMechanicsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.IVehicleTrackedMechanicsView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.finalize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.initialize (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater.onMechanicComponentsUpdate (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_mixins.VehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.ViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehicleTrackedMechanicsUpdater — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.getVehiclesTrackingCtrl (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.startVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopCurrentVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher.stopVehicleMechanicsTracking (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.VehiclesTrackingWatcher — INHERITS → gui.battle_control.controllers.vehicles_tracking.tracking_interfaces.IVehiclesTrackingWatcher (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater — DECLARES_METHOD → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.destroy (Runtime class dictionary)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater — DECLARES_PROPERTY → gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater.view (Runtime property descriptor)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater.ViewUpdater — INHERITS → gui.veh_mechanics.battle.updaters.updaters_common.IViewUpdater (Runtime class __bases__)
- gui.veh_mechanics.battle.updaters.mechanics.tracked_mechanics_updater — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:27Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 28 relationships.
