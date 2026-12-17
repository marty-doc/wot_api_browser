# vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events runtime API

- Module: vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:40Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ClientEventsContainerDebugger", 
    "IWheeledDashEventsLogic", 
    "WheeledDashMiscEvents", 
    "WheeledDashMiscEventsDebugger", 
    "absolute_import"
  ]
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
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

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lateCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "interval", 
      "timeCallback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer"
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/events.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.IWheeledDashEventsLogic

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents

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

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents", 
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

### vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_EVENTS_DEBUG_PREFIX"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainerDebugger — INHERITS → events_debugger.EventsDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer — DECLARES_PROPERTY → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.IWheeledDashEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents — DECLARES_METHOD → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_events.WheeledDashMiscEvents — INHERITS → vehicles.mechanics.generic_mechanics.wheeled_dash.mechanic_interfaces.IWheeledDashEventsLogic (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:40Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
