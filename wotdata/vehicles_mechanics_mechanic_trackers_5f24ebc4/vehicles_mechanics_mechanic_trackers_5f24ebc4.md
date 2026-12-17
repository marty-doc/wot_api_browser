# vehicles.mechanics.mechanic_trackers runtime API

- Module: vehicles.mechanics.mechanic_trackers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:51Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_trackers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IVehicleMechanicsTracker", 
    "IVehicleMechanicsTrackerListener", 
    "IVehicleMechanicsTrackerListenerLogic", 
    "VehicleMechanicsTracker", 
    "absolute_import", 
    "createVehicleMechanicsTracker", 
    "tracker_events", 
    "tracker_interfaces", 
    "typing"
  ]
}

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic"
  ]
}

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic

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

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic", 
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

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic", 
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

### vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate

- Kind: method
- Signature: (self, components)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic", 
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

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleMechanicsTracker__catchMechanicComponent", 
    "_VehicleMechanicsTracker__catchMechanicComponents", 
    "_VehicleMechanicsTracker__lateMechanicComponentHandler", 
    "_VehicleMechanicsTracker__lateMechanicComponentsUpdate", 
    "_VehicleMechanicsTracker__releaseMechanicComponent", 
    "_VehicleMechanicsTracker__releaseMechanicComponents", 
    "destroy", 
    "getTrackedComponent", 
    "lateSubscribe", 
    "onComponentDestroyed", 
    "onDynamicComponentCreated", 
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing", 
    "trackedComponents", 
    "unsubscribe"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
    "events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent

- Kind: method
- Signature: (self, mechanicComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent

- Kind: method
- Signature: (self, mechanicComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanicComponent"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.getTrackedComponent

- Kind: method
- Signature: (self, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanic"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityCatching

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityReleasing

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.trackedComponents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker"
}

### vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/tracker_events.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_trackers.createVehicleMechanicsTracker

- Kind: function
- Signature: (trackedMechanics)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "trackedMechanics"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_trackers/__init__.py", 
    "first_line": 22, 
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

- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic.onMechanicComponentsUpdate (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTrackerListener — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTracker — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.IVehicleMechanicsTracker — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__catchMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentHandler (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__lateMechanicComponentsUpdate (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker._VehicleMechanicsTracker__releaseMechanicComponents (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.getTrackedComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onComponentDestroyed (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_METHOD → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — DECLARES_PROPERTY → vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker.trackedComponents (Runtime property descriptor)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — INHERITS → events_containers.components.life_cycle.interfaces.IComponentLifeCycleListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers.VehicleMechanicsTracker — INHERITS → vehicles.mechanics.mechanic_trackers.tracker_interfaces.IVehicleMechanicsTrackerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_trackers — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers — IMPORTS → vehicles.mechanics.mechanic_trackers.tracker_events (Runtime module namespace reference)
- vehicles.mechanics.mechanic_trackers — IMPORTS → vehicles.mechanics.mechanic_trackers.tracker_interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:51Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 31 relationships.
