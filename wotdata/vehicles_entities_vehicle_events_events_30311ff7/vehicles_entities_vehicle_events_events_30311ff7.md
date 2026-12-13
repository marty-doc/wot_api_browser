# vehicles.entities.vehicle_events.events runtime API

- Module: vehicles.entities.vehicle_events.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:36Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### vehicles.entities.vehicle_events.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ClientEventsContainerDebugger", 
    "IVehicleEventsLogic", 
    "VehicleEvents", 
    "VehicleEventsDebugger", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

### vehicles.entities.vehicle_events.events.ClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "_createLateEvent", 
    "_createTimeIntervalEvent", 
    "hasListeners"
  ], 
  "bases": [
    "events_container.EventsContainer", 
    "events_containers.common.containers.interfaces.IClientEventsContainer"
  ]
}

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

### vehicles.entities.vehicle_events.events.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

### vehicles.entities.vehicle_events.events.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainer"
}

### vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

### vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger"
}

### vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger"
}

### vehicles.entities.vehicle_events.events.IVehicleEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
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

### vehicles.entities.vehicle_events.events.IVehicleEventsLogic.collectAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.IVehicleEventsLogic"
}

### vehicles.entities.vehicle_events.events.VehicleEvents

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

### vehicles.entities.vehicle_events.events.VehicleEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEvents"
}

### vehicles.entities.vehicle_events.events.VehicleEvents.collectAmmoStates

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEvents"
}

### vehicles.entities.vehicle_events.events.VehicleEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEvents"
}

### vehicles.entities.vehicle_events.events.VehicleEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

### vehicles.entities.vehicle_events.events.VehicleEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.entities.vehicle_events.events.VehicleEventsDebugger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger — DECLARES_METHOD → vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger — DECLARES_METHOD → vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainerDebugger — INHERITS → events_debugger.EventsDebugger (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.ClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer — DECLARES_METHOD → vehicles.entities.vehicle_events.events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.ClientEventsContainer — DECLARES_PROPERTY → vehicles.entities.vehicle_events.events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.entities.vehicle_events.events.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.IVehicleEventsLogic — DECLARES_METHOD → vehicles.entities.vehicle_events.events.IVehicleEventsLogic.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.IVehicleEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.VehicleEventsDebugger — DECLARES_METHOD → vehicles.entities.vehicle_events.events.VehicleEventsDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.VehicleEvents — DECLARES_METHOD → vehicles.entities.vehicle_events.events.VehicleEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEvents — DECLARES_METHOD → vehicles.entities.vehicle_events.events.VehicleEvents.collectAmmoStates (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEvents — DECLARES_METHOD → vehicles.entities.vehicle_events.events.VehicleEvents.destroy (Runtime class dictionary)
- vehicles.entities.vehicle_events.events.VehicleEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.entities.vehicle_events.events.VehicleEvents — INHERITS → vehicles.entities.vehicle_events.interfaces.IVehicleEventsLogic (Runtime class __bases__)
- vehicles.entities.vehicle_events.events — IMPORTS → typing (Runtime module namespace reference)
- vehicles.entities.vehicle_events.events — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:36Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 21 relationships.
