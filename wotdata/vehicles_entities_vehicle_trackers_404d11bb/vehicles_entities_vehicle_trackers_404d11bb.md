# vehicles.entities.vehicle_trackers runtime API

- Module: vehicles.entities.vehicle_trackers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:36Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### vehicles.entities.vehicle_trackers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IVehicleEntityTracker", 
    "IVehicleEntityTrackerListener", 
    "IVehicleEntityTrackerListenerLogic", 
    "UNKNOWN_VEHICLE_ID", 
    "VehicleEntityTracker", 
    "absolute_import", 
    "createVehicleEntityTracker", 
    "events", 
    "interfaces"
  ]
}

### vehicles.entities.vehicle_trackers.IVehicleEntityTracker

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

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListener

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

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic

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

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic", 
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

### vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic", 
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

### vehicles.entities.vehicle_trackers.UNKNOWN_VEHICLE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehicleEntityTracker__catchVehicleEntity", 
    "_VehicleEntityTracker__invalidateVehicleEntity", 
    "_VehicleEntityTracker__lateVehicleEntityHandler", 
    "_VehicleEntityTracker__releaseVehicleEntity", 
    "destroy", 
    "lateSubscribe", 
    "onVehicleDestroyed", 
    "onVehicleEntityCreated", 
    "startTracking", 
    "stopTracking", 
    "trackedVehicle", 
    "unsubscribe", 
    "updateTracking"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "events_containers.common.containers.listener.ContainersListener", 
    "vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__catchVehicleEntity

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__invalidateVehicleEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__lateVehicleEntityHandler

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__releaseVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleEntityCreated

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.startTracking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.stopTracking

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.trackedVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker"
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.VehicleEntityTracker.updateTracking

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_trackers.VehicleEntityTracker", 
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
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/events.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_trackers.createVehicleEntityTracker

- Kind: function
- Signature: (vehicleID=0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/vehicles/entities/vehicle_trackers/__init__.py", 
    "first_line": 17, 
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

- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityCatching (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic.onVehicleEntityReleasing (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTrackerListener — INHERITS → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTracker — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.IVehicleEntityTracker — INHERITS → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__catchVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__invalidateVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__lateVehicleEntityHandler (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker._VehicleEntityTracker__releaseVehicleEntity (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.lateSubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.onVehicleEntityCreated (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.startTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.stopTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.unsubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_METHOD → vehicles.entities.vehicle_trackers.VehicleEntityTracker.updateTracking (Runtime class dictionary)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — DECLARES_PROPERTY → vehicles.entities.vehicle_trackers.VehicleEntityTracker.trackedVehicle (Runtime property descriptor)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers.VehicleEntityTracker — INHERITS → vehicles.entities.vehicle_trackers.interfaces.IVehicleEntityTrackerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_trackers — IMPORTS → vehicles.entities.vehicle_trackers.events (Runtime module namespace reference)
- vehicles.entities.vehicle_trackers — IMPORTS → vehicles.entities.vehicle_trackers.interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:36Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 26 relationships.
