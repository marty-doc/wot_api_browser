# vehicles.entities.vehicle_events.interfaces runtime API

- Module: vehicles.entities.vehicle_events.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:35Z
- Symbols: 30
- Resources: 0

## Runtime symbols

### vehicles.entities.vehicle_events.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IVehicleEvents", 
    "IVehicleEventsListener", 
    "IVehicleEventsListenerLogic", 
    "IVehicleEventsLogic", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer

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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer", 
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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer", 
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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer", 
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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer"
}

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer", 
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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainer", 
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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener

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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener", 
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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener", 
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

### vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener", 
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

### vehicles.entities.vehicle_events.interfaces.IVehicleEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic"
  ]
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onCurrentShellChanged", 
    "onDiscreteShotDone", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onObserverVehicleDataUpdated", 
    "onShowDamageFromShot", 
    "onSiegeStateUpdated", 
    "onVehicleDestroyed", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ammoStates"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotParamsList"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDiscreteShotDone

- Kind: method
- Signature: (self, gunInstallationSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationSlot"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onShowDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "attackerID", 
      "hitPoints", 
      "effectsIndex", 
      "damageFactor", 
      "lastMaterialIsShield"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newState", 
      "timeToNextMode"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, oldHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "newHealth", 
      "oldHealth"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "collectAmmoStates", 
    "onAppearanceReady", 
    "onAppearanceReset", 
    "onCollectAmmoStates", 
    "onCollectShotParams", 
    "onCurrentShellChanged", 
    "onDiscreteShotDone", 
    "onDynamicComponentCreated", 
    "onDynamicComponentDestroyed", 
    "onObserverVehicleDataUpdated", 
    "onShowDamageFromShot", 
    "onSiegeStateUpdated", 
    "onVehicleDestroyed", 
    "onVehicleHealthChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic.collectAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/entities/vehicle_events/interfaces.py", 
    "first_line": 33, 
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

- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer — DECLARES_PROPERTY → vehicles.entities.vehicle_events.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.entities.vehicle_events.interfaces.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsListener — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces.IVehicleEvents — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:35Z | runtime_introspection | Read-only REPL inventory: 30 symbols and 32 relationships.
