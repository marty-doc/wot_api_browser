# events_containers.common.containers.interfaces runtime API

- Module: events_containers.common.containers.interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:35Z
- Symbols: 12
- Resources: 0

## Runtime symbols

### events_containers.common.containers.interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IClientEventsContainer", 
    "IClientEventsContainerListener", 
    "absolute_import", 
    "typing"
  ]
}

### events_containers.common.containers.interfaces.IClientEventsContainer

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

### events_containers.common.containers.interfaces.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer", 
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

### events_containers.common.containers.interfaces.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer", 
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

### events_containers.common.containers.interfaces.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer", 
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

### events_containers.common.containers.interfaces.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer"
}

### events_containers.common.containers.interfaces.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer", 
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

### events_containers.common.containers.interfaces.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainer", 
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

### events_containers.common.containers.interfaces.IClientEventsContainerListener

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

### events_containers.common.containers.interfaces.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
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

### events_containers.common.containers.interfaces.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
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

### events_containers.common.containers.interfaces.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.interfaces.IClientEventsContainerListener", 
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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- events_containers.common.containers.interfaces.IClientEventsContainerListener — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainerListener — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainerListener — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainer.debugEvents (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainer.destroy (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.interfaces.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- events_containers.common.containers.interfaces.IClientEventsContainer — DECLARES_PROPERTY → events_containers.common.containers.interfaces.IClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers.interfaces.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:35Z | runtime_introspection | Read-only REPL inventory: 12 symbols and 12 relationships.
