# vehicles.mechanics.mechanic_states runtime API

- Module: vehicles.mechanics.mechanic_states
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:50Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_states

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "IMechanicStatesListener", 
    "IMechanicStatesListenerLogic", 
    "MechanicStatesEvents", 
    "SERVER_TICK_LENGTH", 
    "absolute_import", 
    "activateEventsContainer", 
    "createMechanicStatesEvents", 
    "mechanic_events", 
    "mechanic_interfaces", 
    "typing"
  ]
}

### vehicles.mechanics.mechanic_states.IMechanicState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_states.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.IMechanicStatesComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getMechanicState", 
    "statesEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_states.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesComponent"
}

### vehicles.mechanics.mechanic_states.IMechanicStatesEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainer", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic"
  ]
}

### vehicles.mechanics.mechanic_states.IMechanicStatesListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
    "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic"
  ]
}

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "onStateObservation", 
    "onStatePrepared", 
    "onStateTick", 
    "onStateTransition"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prevState", 
      "newState"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_states/mechanic_interfaces.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.mechanic_states.MechanicStatesEvents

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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared

- Kind: method
- Signature: (self, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__tickState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._getComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents._isStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.processStatePrepared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.MechanicStatesEvents.updateMechanicState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.MechanicStatesEvents", 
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

### vehicles.mechanics.mechanic_states.SERVER_TICK_LENGTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### vehicles.mechanics.mechanic_states.activateEventsContainer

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

### vehicles.mechanics.mechanic_states.createMechanicStatesEvents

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

- vehicles.mechanics.mechanic_states.IMechanicStatesComponent — DECLARES_METHOD → vehicles.mechanics.mechanic_states.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesComponent — DECLARES_PROPERTY → vehicles.mechanics.mechanic_states.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicStatesListener — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.IMechanicState — DECLARES_METHOD → vehicles.mechanics.mechanic_states.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__lateStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents._MechanicStatesEvents__tickState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents._createEventsDebugger (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents._getComponent (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents._isStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — DECLARES_METHOD → vehicles.mechanics.mechanic_states.MechanicStatesEvents.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — INHERITS → events_containers.common.containers.events.ClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.MechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states — IMPORTS → typing (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states — IMPORTS → vehicles.mechanics.mechanic_states.mechanic_events (Runtime module namespace reference)
- vehicles.mechanics.mechanic_states — IMPORTS → vehicles.mechanics.mechanic_states.mechanic_interfaces (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:50Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 29 relationships.
