# events_container runtime API

- Module: events_container
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:11Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### events_container

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ContextEvent", 
    "Event", 
    "EventManager", 
    "EventsContainer", 
    "EventsDebugger", 
    "SafeEvent", 
    "SynchronousEvent", 
    "absolute_import", 
    "typing"
  ]
}

### events_container.ContextEvent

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

### events_container.ContextEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.ContextEvent"
}

### events_container.ContextEvent.subscribe

- Kind: method
- Signature: (self, delegate, *contextIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.ContextEvent"
}

### events_container.ContextEvent.unsubscribe

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.ContextEvent"
}

### events_container.Event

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

### events_container.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.Event"
}

### events_container.EventManager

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

### events_container.EventManager.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventManager"
}

### events_container.EventManager.hasAnyListener

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_container.EventManager"
}

### events_container.EventManager.register

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventManager"
}

### events_container.EventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_coreIntegration", 
    "_createContextEvent", 
    "_createCoreIntegration", 
    "_createEvent", 
    "_createEventsDebugger", 
    "_createSynchronousEvent", 
    "_createUnsafeEvent", 
    "_debugger", 
    "_eventManager", 
    "attachCoreEvents", 
    "clear", 
    "debugEvents", 
    "destroy", 
    "onEventsContainerDestroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_container.EventsContainer._createContextEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer._createEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer._createSynchronousEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer._createUnsafeEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer.attachCoreEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsContainer"
}

### events_container.EventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_buildDebugString", 
    "_getDebugPrefix", 
    "_iterEventNames", 
    "_shouldHandle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### events_container.EventsDebugger._buildDebugString

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsDebugger"
}

### events_container.EventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsDebugger"
}

### events_container.EventsDebugger._iterEventNames

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsDebugger"
}

### events_container.EventsDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_container.EventsDebugger"
}

### events_container.SafeEvent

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

### events_container.SynchronousEvent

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- events_container.ContextEvent — DECLARES_METHOD → events_container.ContextEvent.clear (Runtime class dictionary)
- events_container.ContextEvent — DECLARES_METHOD → events_container.ContextEvent.subscribe (Runtime class dictionary)
- events_container.ContextEvent — DECLARES_METHOD → events_container.ContextEvent.unsubscribe (Runtime class dictionary)
- events_container.ContextEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- events_container.EventManager — DECLARES_METHOD → events_container.EventManager.clear (Runtime class dictionary)
- events_container.EventManager — DECLARES_METHOD → events_container.EventManager.register (Runtime class dictionary)
- events_container.EventManager — DECLARES_PROPERTY → events_container.EventManager.hasAnyListener (Runtime property descriptor)
- events_container.EventManager — INHERITS → __builtin__.object (Runtime class __bases__)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer._createContextEvent (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer._createCoreIntegration (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer._createEvent (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer._createEventsDebugger (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer._createSynchronousEvent (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer._createUnsafeEvent (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer.attachCoreEvents (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer.clear (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer.debugEvents (Runtime class dictionary)
- events_container.EventsContainer — DECLARES_METHOD → events_container.EventsContainer.destroy (Runtime class dictionary)
- events_container.EventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- events_container.EventsDebugger — DECLARES_METHOD → events_container.EventsDebugger._buildDebugString (Runtime class dictionary)
- events_container.EventsDebugger — DECLARES_METHOD → events_container.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_container.EventsDebugger — DECLARES_METHOD → events_container.EventsDebugger._iterEventNames (Runtime class dictionary)
- events_container.EventsDebugger — DECLARES_METHOD → events_container.EventsDebugger._shouldHandle (Runtime class dictionary)
- events_container.EventsDebugger — INHERITS → __builtin__.object (Runtime class __bases__)
- events_container.Event — DECLARES_METHOD → events_container.Event.clear (Runtime class dictionary)
- events_container.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- events_container.SafeEvent — INHERITS → Event.Event (Runtime class __bases__)
- events_container.SynchronousEvent — INHERITS → Event.Event (Runtime class __bases__)
- events_container — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:24Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 29 relationships.
