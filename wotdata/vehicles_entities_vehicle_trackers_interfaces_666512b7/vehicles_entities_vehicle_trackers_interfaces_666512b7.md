# vehicles.entities.vehicle_trackers.interfaces runtime API

- Module: vehicles.entities.vehicle_trackers.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:36Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### vehicles.entities.vehicle_trackers.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IVehicleEntityTracker", 
    "IVehicleEntityTrackerListener", 
    "IVehicleEntityTrackerListenerLogic", 
    "IVehicleEntityTrackerLogic", 
    "UNKNOWN_VEHICLE_ID", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "attachCFGEvents", 
    "debugEvents", 
    "destroy", 
    "hasListeners", 
    "lateSubscribe", 
    "onEventsContainerDestroy", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer"
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic"
  ]
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic"
  ]
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/interfaces.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/interfaces.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onVehicleEntityCatching", 
    "onVehicleEntityReleasing", 
    "startTracking", 
    "stopTracking", 
    "trackedVehicle", 
    "updateTracking"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.startTracking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/interfaces.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.stopTracking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/interfaces.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.trackedVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic"
}

### vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.updateTracking

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      ""
    ], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/interfaces.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.interfaces.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer — DECLARES_PROPERTY → vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.interfaces.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListener — INHERITS → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.startTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.stopTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic — DECLARES_METHOD → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.updateTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic — DECLARES_PROPERTY → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic.trackedVehicle (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTracker — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTracker — INHERITS → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:36Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 24 relationships.
