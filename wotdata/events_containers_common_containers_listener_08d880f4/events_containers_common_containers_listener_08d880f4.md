# events_containers.common.containers.listener runtime API

- Module: events_containers.common.containers.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:35Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### events_containers.common.containers.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "ContainersListener", 
    "EventsHandler", 
    "IClientEventsContainerListener", 
    "absolute_import", 
    "typing"
  ]
}

### events_containers.common.containers.listener.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### events_containers.common.containers.listener.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.ContainersListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.containers.listener.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.ContainersListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/events_containers/common/containers/listener.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.containers.listener.EventsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_subscribeToEvents", 
    "_unsubscribeFromEvents", 
    "onEventsContainerDestroy", 
    "subscribeTo", 
    "unsubscribeFrom"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_containers.common.containers.listener.EventsHandler._subscribeToEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.EventsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.containers.listener.EventsHandler._unsubscribeFromEvents

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.EventsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.containers.listener.EventsHandler.onEventsContainerDestroy

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.EventsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.containers.listener.EventsHandler.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.EventsHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "events", 
      "raiseException"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.containers.listener.EventsHandler.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.EventsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "events"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/events_handler.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### events_containers.common.containers.listener.IClientEventsContainerListener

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

### events_containers.common.containers.listener.IClientEventsContainerListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.IClientEventsContainerListener", 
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

### events_containers.common.containers.listener.IClientEventsContainerListener.subscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.IClientEventsContainerListener", 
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

### events_containers.common.containers.listener.IClientEventsContainerListener.unsubscribeFrom

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.listener.IClientEventsContainerListener", 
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

- events_containers.common.containers.listener.ContainersListener — DECLARES_METHOD → events_containers.common.containers.listener.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.ContainersListener — DECLARES_METHOD → events_containers.common.containers.listener.ContainersListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.common.containers.listener.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- events_containers.common.containers.listener.EventsHandler — DECLARES_METHOD → events_containers.common.containers.listener.EventsHandler._subscribeToEvents (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler — DECLARES_METHOD → events_containers.common.containers.listener.EventsHandler._unsubscribeFromEvents (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler — DECLARES_METHOD → events_containers.common.containers.listener.EventsHandler.onEventsContainerDestroy (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler — DECLARES_METHOD → events_containers.common.containers.listener.EventsHandler.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler — DECLARES_METHOD → events_containers.common.containers.listener.EventsHandler.unsubscribeFrom (Runtime class dictionary)
- events_containers.common.containers.listener.EventsHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.listener.IClientEventsContainerListener — DECLARES_METHOD → events_containers.common.containers.listener.IClientEventsContainerListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.IClientEventsContainerListener — DECLARES_METHOD → events_containers.common.containers.listener.IClientEventsContainerListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.listener.IClientEventsContainerListener — DECLARES_METHOD → events_containers.common.containers.listener.IClientEventsContainerListener.unsubscribeFrom (Runtime class dictionary)
- events_containers.common.containers.listener.IClientEventsContainerListener — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.listener — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:35Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
