# vehicles.mechanics.generic_mechanics.wheeled_dash runtime API

- Module: vehicles.mechanics.generic_mechanics.wheeled_dash
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:40Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.wheeled_dash

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "IWheeledDashEvents", 
    "IWheeledDashListenerLogic", 
    "WheeledDashMiscEvents", 
    "absolute_import", 
    "activateEventsContainer", 
    "createWheeledDashMiscEvents", 
    "mechanic_events", 
    "mechanic_interfaces"
  ]
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic"
  ]
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "onImpulseStarted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic.onImpulseStarted

- Kind: method
- Signature: (self, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic"
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_createEventsDebugger"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic"
  ]
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents"
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.createWheeledDashMiscEvents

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

- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashEvents — INHERITS → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic.onImpulseStarted (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents — INHERITS → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash — IMPORTS → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.generic_mechanics.wheeled_dash — IMPORTS → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:40Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 9 relationships.
