# Event runtime API

- Module: Event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:24Z
- Symbols: 36
- Resources: 0

## Runtime symbols

### Event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 10, 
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
  "owner_class": "Event.ContextEvent"
}

### Event.ContextEvent.subscribe

- Kind: method
- Signature: (self, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.ContextEvent"
}

### Event.ContextEvent.unsubscribe

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.ContextEvent"
}

### Event.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "owner_class": "Event.Event"
}

### Event.EventCallback

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "Event.EventCallback"
}

### Event.EventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "Event.EventManager"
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
  "owner_class": "Event.EventManager"
}

### Event.EventsSubscriber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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
  "owner_class": "Event.EventsSubscriber"
}

### Event.EventsSubscriber.subscribeToContextEvent

- Kind: method
- Signature: (self, event, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventsSubscriber"
}

### Event.EventsSubscriber.subscribeToEvent

- Kind: method
- Signature: (self, event, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventsSubscriber"
}

### Event.EventsSubscriber.unsubscribeFromAllEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.EventsSubscriber"
}

### Event.Handler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "Event.Handler"
}

### Event.Handler.set

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.Handler"
}

### Event.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### Event.LateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "owner_class": "Event.LateEvent"
}

### Event.LateEvent.lateAdd

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.LateEvent"
}

### Event.SafeEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 7, 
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
  "owner_class": "Event.SuspendedEvent"
}

### Event.SuspendedEventManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "Event.SuspendedEventManager"
}

### Event.SuspendedEventManager.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager"
}

### Event.SuspendedEventManager.resume

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager"
}

### Event.SuspendedEventManager.suspend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager"
}

### Event.SuspendedEventManager.suspendEvent

- Kind: method
- Signature: (self, e, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "Event.SuspendedEventManager"
}

### Event.WeakMethodProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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
  "callable": true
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

- 2026-12-12T22:40:24Z | runtime_introspection | Read-only REPL inventory: 36 symbols and 33 relationships.
