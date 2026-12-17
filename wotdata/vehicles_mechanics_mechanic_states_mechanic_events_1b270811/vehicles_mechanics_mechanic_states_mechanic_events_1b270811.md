# vehicles.mechanics.mechanic_states.mechanic_events runtime API

- Module: vehicles.mechanics.mechanic_states.mechanic_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:51Z
- Symbols: 24
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_states.mechanic_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "ClientEventsContainer", 
    "IMechanicStatesEventsLogic", 
    "MechanicStatesEvents", 
    "MechanicStatesEventsDebugger", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

### vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

### vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/components/common/events.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer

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

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer"
}

### vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition", 
    "processStatePrepared", 
    "updateMechanicState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.processStatePrepared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.updateMechanicState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_MechanicStatesEvents__lateStateObservation", 
    "_MechanicStatesEvents__lateStatePrepared", 
    "_MechanicStatesEvents__tickState", 
    "_createEventsDebugger", 
    "_getComponent", 
    "_isStateTransition", 
    "destroy", 
    "lateSubscribe", 
    "processStatePrepared", 
    "updateMechanicState"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "handler"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._isStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.processStatePrepared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.updateMechanicState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_events.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEventsDebugger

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
    "events_containers.components.common.events.ClientComponentEventsDebugger"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientComponentEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer — DECLARES_PROPERTY → vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.IMechanicStatesEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEventsDebugger — INHERITS → events_containers.components.common.events.ClientComponentEventsDebugger (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events.MechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_events — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states.mechanic_events — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:51Z | runtime_introspection | Read-only REPL inventory: 24 symbols and 27 relationships.
