# vehicles.mechanics.generic_mechanics.wheeled_dash runtime API

- Module: vehicles.mechanics.generic_mechanics.wheeled_dash
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:40Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.wheeled_dash

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "attribute_count": 0, 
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
  "attribute_count": 1, 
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
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.IWheeledDashListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/wheeled_dash/mechanic_interfaces.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.WheeledDashMiscEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/generic_mechanics/wheeled_dash/mechanic_events.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.activateEventsContainer

- Kind: function
- Signature: (withDebug=True, withCGF=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "withDebug", 
      "withCGF"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "True", 
      "True"
    ], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.createWheeledDashMiscEvents

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/container_wrappers.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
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

- 2026-12-17T13:14:40Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 9 relationships.
