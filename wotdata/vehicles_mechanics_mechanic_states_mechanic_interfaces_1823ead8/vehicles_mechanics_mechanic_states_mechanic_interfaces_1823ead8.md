# vehicles.mechanics.mechanic_states.mechanic_interfaces runtime API

- Module: vehicles.mechanics.mechanic_states.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:51Z
- Symbols: 27
- Resources: 0

## Runtime symbols

### vehicles.mechanics.mechanic_states.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "IMechanicState", 
    "IMechanicStatesComponent", 
    "IMechanicStatesEvents", 
    "IMechanicStatesEventsLogic", 
    "IMechanicStatesListener", 
    "IMechanicStatesListenerLogic", 
    "absolute_import"
  ]
}

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer"
}

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState.isTransition

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.getMechanicState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.statesEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent"
}

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEvents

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.processStatePrepared

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.updateMechanicState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListener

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic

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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateObservation

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStatePrepared

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTick

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic", 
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

### vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTransition

- Kind: method
- Signature: (self, prevState, newState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer — DECLARES_PROPERTY → vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.getMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent — DECLARES_PROPERTY → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent.statesEvents (Runtime property descriptor)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.processStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic.updateMechanicState (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEvents — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEvents — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesEventsLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateObservation (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStatePrepared (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTick (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic.onStateTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListener — INHERITS → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicStatesListenerLogic (Runtime class __bases__)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState — DECLARES_METHOD → vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState.isTransition (Runtime class dictionary)
- vehicles.mechanics.mechanic_states.mechanic_interfaces.IMechanicState — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:51Z | runtime_introspection | Read-only REPL inventory: 27 symbols and 28 relationships.
