# vehicles.mechanics.gun_mechanics.temperature.common runtime API

- Module: vehicles.mechanics.gun_mechanics.temperature.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:44Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.temperature.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "ITemperatureComponentParams", 
    "ITemperatureMechanicState", 
    "SERVER_TICK_LENGTH", 
    "TemperatureComponentParams", 
    "TemperatureMechanicState", 
    "TemperatureStatesEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createTemperatureStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "mechanic_models", 
    "typing"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "coolingPerSec", 
    "maxTemperature"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.coolingPerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "currentTemperature", 
    "maxTemperature", 
    "state", 
    "temperatureProgress"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.currentTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.temperatureProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "coolingPerSec", 
    "maxTemperature"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.coolingPerSec

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_TemperatureMechanicState__getCurrentTemperature", 
    "currentTemperature", 
    "getTransitionKey", 
    "isTransition", 
    "maxTemperature", 
    "state", 
    "temperatureProgress"
  ], 
  "bases": [
    "vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature

- Kind: method
- Signature: (this, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.currentTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.getTransitionKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.maxTemperature

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.temperatureProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState"
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_createCoreIntegration"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents"
  ]
}

### vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents"
}

### vehicles.mechanics.gun_mechanics.temperature.common.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.gun_mechanics.temperature.common.createTemperatureStatesEvents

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

- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureComponentParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.ITemperatureMechanicState — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.coolingPerSec (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureComponentParams — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureComponentParams (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState._TemperatureMechanicState__getCurrentTemperature (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.getTransitionKey (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.currentTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.maxTemperature (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.state (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState.temperatureProgress (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureMechanicState — INHERITS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces.ITemperatureMechanicState (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.temperature.common.TemperatureStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.temperature.common — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.gun_mechanics.temperature.common — IMPORTS → vehicles.mechanics.gun_mechanics.temperature.common.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:44Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
