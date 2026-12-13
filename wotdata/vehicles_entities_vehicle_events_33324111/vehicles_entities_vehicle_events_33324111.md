# vehicles.entities.vehicle_events runtime API

- Module: vehicles.entities.vehicle_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:36Z
- Symbols: 23
- Resources: 0

## Runtime symbols

### vehicles.entities.vehicle_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "IVehicleEvents", 
    "IVehicleEventsListener", 
    "IVehicleEventsListenerLogic", 
    "VehicleEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createVehicleEvents", 
    "events", 
    "interfaces", 
    "typing"
  ]
}

### vehicles.entities.vehicle_events.IVehicleEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic"
  ]
}

### vehicles.entities.vehicle_events.IVehicleEventsListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic"
  ]
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectAmmoStates

- Kind: method
- Signature: (self, ammoStates)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectShotParams

- Kind: method
- Signature: (self, shotParamsList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCurrentShellChanged

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDiscreteShotDone

- Kind: method
- Signature: (self, gunInstallationSlot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentCreated

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onShowDamageFromShot

- Kind: method
- Signature: (self, attackerID, hitPoints, effectsIndex, damageFactor, lastMaterialIsShield)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onSiegeStateUpdated

- Kind: method
- Signature: (self, newState, timeToNextMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleDestroyed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleHealthChanged

- Kind: method
- Signature: (self, vehicleID, newHealth, oldHealth)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.IVehicleEventsListenerLogic"
}

### vehicles.entities.vehicle_events.VehicleEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createEventsDebugger", 
    "collectAmmoStates", 
    "destroy"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic"
  ]
}

### vehicles.entities.vehicle_events.VehicleEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.VehicleEvents"
}

### vehicles.entities.vehicle_events.VehicleEvents.collectAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.VehicleEvents"
}

### vehicles.entities.vehicle_events.VehicleEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.VehicleEvents"
}

### vehicles.entities.vehicle_events.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.entities.vehicle_events.createVehicleEvents

- Kind: function
- Signature: (*args, **kwargs)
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

- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReady (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onAppearanceReset (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCollectShotParams (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onCurrentShellChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDiscreteShotDone (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentCreated (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onDynamicComponentDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onObserverVehicleDataUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onShowDamageFromShot (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onSiegeStateUpdated (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleDestroyed (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.IVehicleEventsListenerLogic.onVehicleHealthChanged (Runtime class dictionary)
- vehicles.entities.vehicle_events.IVehicleEventsListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.IVehicleEventsListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.entities.vehicle_events.IVehicleEventsListener — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsListenerLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.IVehicleEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.IVehicleEvents — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.VehicleEvents — DECLARES_METHOD → vehicles.entities.vehicle_events.VehicleEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.entities.vehicle_events.VehicleEvents — DECLARES_METHOD → vehicles.entities.vehicle_events.VehicleEvents.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.VehicleEvents — DECLARES_METHOD → vehicles.entities.vehicle_events.VehicleEvents.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_events.VehicleEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.VehicleEvents — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events — IMPORTS → typing (Runtime module namespace reference)
- vehicles.entities.vehicle_events — IMPORTS → vehicles.entities.vehicle_events.events (Runtime module namespace reference)
- vehicles.entities.vehicle_events — IMPORTS → vehicles.entities.vehicle_events.interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:36Z | runtime_introspection | Read-only REPL inventory: 23 symbols and 26 relationships.
