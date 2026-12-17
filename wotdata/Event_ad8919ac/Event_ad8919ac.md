# Event runtime API

- Module: Event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:33Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### Event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ContextEvent", 
    "Event", 
    "EventCallback", 
    "EventManager", 
    "EventsSubscriber", 
    "Handler", 
    "LOG_CURRENT_EXCEPTION", 
    "LateEvent", 
    "SafeEvent", 
    "SuspendedEvent", 
    "SuspendedEventManager", 
    "WeakMethodProxy", 
    "absolute_import", 
    "viewvalues"
  ]
}

### Event.ContextEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_ContextEvent__allContexts", 
    "clear", 
    "subscribe", 
    "unsubscribe"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Event.ContextEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.ContextEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.ContextEvent.subscribe

- Kind: method
- Signature: (self, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.ContextEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delegate"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 281, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Event.ContextEvent.unsubscribe

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.ContextEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### Event.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.Event", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.EventCallback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_callback", 
    "callback", 
    "event"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Event.EventCallback.callback

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventCallback", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Event.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Event.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Event.EventManager"
}

### Event.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 162, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addCallbackOnUnsubscribe", 
    "subscribeToContextEvent", 
    "subscribeToEvent", 
    "unsubscribeFromAllEvents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Event.EventsSubscriber.addCallbackOnUnsubscribe

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventsSubscriber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### Event.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventsSubscriber", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventsSubscriber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.Handler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_Handler__delegate", 
    "clear", 
    "set"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### Event.Handler.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.Handler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.Handler.set

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.Handler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.LateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_LateEvent__lateCallback", 
    "clear", 
    "lateAdd"
  ], 
  "bases": [
    "Event.SafeEvent"
  ]
}

### Event.LateEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.LateEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.LateEvent.lateAdd

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.LateEvent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delegate"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Event.Event"
  ]
}

### Event.SuspendedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_SuspendedEvent__manager", 
    "clear"
  ], 
  "bases": [
    "Event.Event"
  ]
}

### Event.SuspendedEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEvent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 185, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.SuspendedEventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_SuspendedEventManager__isSuspended", 
    "_SuspendedEventManager__suspendedEvents", 
    "clear", 
    "isSuspended", 
    "resume", 
    "suspend", 
    "suspendEvent"
  ], 
  "bases": [
    "Event.EventManager"
  ]
}

### Event.SuspendedEventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.SuspendedEventManager.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.SuspendedEventManager.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.SuspendedEventManager.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### Event.SuspendedEventManager.suspendEvent

- Kind: method
- Signature: (self, e, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "e"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/common/Event.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### Event.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### Event.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Event.ContextEvent — DECLARES_METHOD → Event.ContextEvent.clear (Runtime class dictionary)
- Event.ContextEvent — DECLARES_METHOD → Event.ContextEvent.subscribe (Runtime class dictionary)
- Event.ContextEvent — DECLARES_METHOD → Event.ContextEvent.unsubscribe (Runtime class dictionary)
- Event.ContextEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- Event.EventCallback — DECLARES_METHOD → Event.EventCallback.callback (Runtime class dictionary)
- Event.EventCallback — INHERITS → __builtin__.object (Runtime class __bases__)
- Event.EventManager — DECLARES_METHOD → Event.EventManager.clear (Runtime class dictionary)
- Event.EventManager — DECLARES_METHOD → Event.EventManager.register (Runtime class dictionary)
- Event.EventManager — DECLARES_PROPERTY → Event.EventManager.hasAnyListener (Runtime property descriptor)
- Event.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- Event.EventsSubscriber — DECLARES_METHOD → Event.EventsSubscriber.addCallbackOnUnsubscribe (Runtime class dictionary)
- Event.EventsSubscriber — DECLARES_METHOD → Event.EventsSubscriber.subscribeToContextEvent (Runtime class dictionary)
- Event.EventsSubscriber — DECLARES_METHOD → Event.EventsSubscriber.subscribeToEvent (Runtime class dictionary)
- Event.EventsSubscriber — DECLARES_METHOD → Event.EventsSubscriber.unsubscribeFromAllEvents (Runtime class dictionary)
- Event.EventsSubscriber — INHERITS → __builtin__.object (Runtime class __bases__)
- Event.Event — DECLARES_METHOD → Event.Event.clear (Runtime class dictionary)
- Event.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- Event.Handler — DECLARES_METHOD → Event.Handler.clear (Runtime class dictionary)
- Event.Handler — DECLARES_METHOD → Event.Handler.set (Runtime class dictionary)
- Event.Handler — INHERITS → __builtin__.object (Runtime class __bases__)
- Event.LateEvent — DECLARES_METHOD → Event.LateEvent.clear (Runtime class dictionary)
- Event.LateEvent — DECLARES_METHOD → Event.LateEvent.lateAdd (Runtime class dictionary)
- Event.LateEvent — INHERITS → Event.SafeEvent (Runtime class __bases__)
- Event.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- Event.SuspendedEventManager — DECLARES_METHOD → Event.SuspendedEventManager.clear (Runtime class dictionary)
- Event.SuspendedEventManager — DECLARES_METHOD → Event.SuspendedEventManager.isSuspended (Runtime class dictionary)
- Event.SuspendedEventManager — DECLARES_METHOD → Event.SuspendedEventManager.resume (Runtime class dictionary)
- Event.SuspendedEventManager — DECLARES_METHOD → Event.SuspendedEventManager.suspend (Runtime class dictionary)
- Event.SuspendedEventManager — DECLARES_METHOD → Event.SuspendedEventManager.suspendEvent (Runtime class dictionary)
- Event.SuspendedEventManager — INHERITS → Event.EventManager (Runtime class __bases__)
- Event.SuspendedEvent — DECLARES_METHOD → Event.SuspendedEvent.clear (Runtime class dictionary)
- Event.SuspendedEvent — INHERITS → Event.Event (Runtime class __bases__)
- Event.WeakMethodProxy — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:33Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 33 relationships.
