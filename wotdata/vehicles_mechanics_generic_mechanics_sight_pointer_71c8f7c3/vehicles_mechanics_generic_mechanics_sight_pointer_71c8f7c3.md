# vehicles.mechanics.generic_mechanics.sight_pointer runtime API

- Module: vehicles.mechanics.generic_mechanics.sight_pointer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:39Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.sight_pointer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "IMechanicStatesComponent", 
    "SERVER_TICK_LENGTH", 
    "SightPointerStatesEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createSightPointerStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "typing"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createCoreIntegration", 
    "_createEventsDebugger", 
    "updateComponentParams"
  ], 
  "bases": [
    "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
    "vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents"
  ]
}

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents.updateComponentParams

- Kind: method
- Signature: (self, maxAngle, minAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents"
}

### vehicles.mechanics.generic_mechanics.sight_pointer.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.generic_mechanics.sight_pointer.createSightPointerStatesEvents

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

- vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.sight_pointer.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents.updateComponentParams (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents — INHERITS → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces.ISightPointerStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer.SightPointerStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.sight_pointer — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer — IMPORTS → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.sight_pointer — IMPORTS → vehicles.mechanics.generic_mechanics.sight_pointer.mechanic_interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:39Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
