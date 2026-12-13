# events_containers.common.containers.events runtime API

- Module: events_containers.common.containers.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:25Z
- Symbols: 41
- Resources: 0

## Runtime symbols

### events_containers.common.containers.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ClientEventsContainer", 
    "ClientEventsContainerCoreIntegration", 
    "ClientEventsContainerDebugger", 
    "ContainersListener", 
    "EventsContainer", 
    "EventsDebugger", 
    "IClientEventsContainer", 
    "LateEvent", 
    "absolute_import"
  ]
}

### events_containers.common.containers.events.ClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### events_containers.common.containers.events.ClientEventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

### events_containers.common.containers.events.ClientEventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

### events_containers.common.containers.events.ClientEventsContainer._createLateEvent

- Kind: method
- Signature: (self, lateCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

### events_containers.common.containers.events.ClientEventsContainer._createTimeIntervalEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

### events_containers.common.containers.events.ClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.events.ClientEventsContainer"
}

### events_containers.common.containers.events.ClientEventsContainerCoreIntegration

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_attachToEventsContainer"
  ], 
  "bases": [
    "events_containers.common.containers.listener.ContainersListener"
  ]
}

### events_containers.common.containers.events.ClientEventsContainerCoreIntegration._attachToEventsContainer

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainerCoreIntegration"
}

### events_containers.common.containers.events.ClientEventsContainerDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "IGNORED_EVENTS", 
    "_getDebugPrefix", 
    "_shouldHandle"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

### events_containers.common.containers.events.ClientEventsContainerDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainerDebugger"
}

### events_containers.common.containers.events.ClientEventsContainerDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ClientEventsContainerDebugger"
}

### events_containers.common.containers.events.ContainersListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "lateSubscribeTo", 
    "subscribeTo"
  ], 
  "bases": [
    "events_handler.EventsHandler", 
    "events_containers.common.containers.interfaces.IClientEventsContainerListener"
  ]
}

### events_containers.common.containers.events.ContainersListener.lateSubscribeTo

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ContainersListener"
}

### events_containers.common.containers.events.ContainersListener.subscribeTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.ContainersListener"
}

### events_containers.common.containers.events.EventsContainer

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

### events_containers.common.containers.events.EventsContainer._createContextEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer._createEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer._createSynchronousEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer._createUnsafeEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer.attachCoreEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsContainer"
}

### events_containers.common.containers.events.EventsDebugger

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

### events_containers.common.containers.events.EventsDebugger._buildDebugString

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

### events_containers.common.containers.events.EventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

### events_containers.common.containers.events.EventsDebugger._iterEventNames

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

### events_containers.common.containers.events.EventsDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.EventsDebugger"
}

### events_containers.common.containers.events.IClientEventsContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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

### events_containers.common.containers.events.IClientEventsContainer.attachCFGEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

### events_containers.common.containers.events.IClientEventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

### events_containers.common.containers.events.IClientEventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

### events_containers.common.containers.events.IClientEventsContainer.hasListeners

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

### events_containers.common.containers.events.IClientEventsContainer.lateSubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

### events_containers.common.containers.events.IClientEventsContainer.unsubscribe

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.IClientEventsContainer"
}

### events_containers.common.containers.events.LateEvent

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

### events_containers.common.containers.events.LateEvent.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.LateEvent"
}

### events_containers.common.containers.events.LateEvent.lateAdd

- Kind: method
- Signature: (self, delegate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.common.containers.events.LateEvent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- events_containers.common.containers.events.ClientEventsContainerCoreIntegration — DECLARES_METHOD → events_containers.common.containers.events.ClientEventsContainerCoreIntegration._attachToEventsContainer (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainerCoreIntegration — INHERITS → events_containers.common.containers.listener.ContainersListener (Runtime class __bases__)
- events_containers.common.containers.events.ClientEventsContainerDebugger — DECLARES_METHOD → events_containers.common.containers.events.ClientEventsContainerDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainerDebugger — DECLARES_METHOD → events_containers.common.containers.events.ClientEventsContainerDebugger._shouldHandle (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainerDebugger — INHERITS → events_debugger.EventsDebugger (Runtime class __bases__)
- events_containers.common.containers.events.ClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.ClientEventsContainer._createCoreIntegration (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.ClientEventsContainer._createEventsDebugger (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.ClientEventsContainer._createLateEvent (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.ClientEventsContainer._createTimeIntervalEvent (Runtime class dictionary)
- events_containers.common.containers.events.ClientEventsContainer — DECLARES_PROPERTY → events_containers.common.containers.events.ClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers.events.ClientEventsContainer — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- events_containers.common.containers.events.ClientEventsContainer — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainer (Runtime class __bases__)
- events_containers.common.containers.events.ContainersListener — DECLARES_METHOD → events_containers.common.containers.events.ContainersListener.lateSubscribeTo (Runtime class dictionary)
- events_containers.common.containers.events.ContainersListener — DECLARES_METHOD → events_containers.common.containers.events.ContainersListener.subscribeTo (Runtime class dictionary)
- events_containers.common.containers.events.ContainersListener — INHERITS → events_containers.common.containers.interfaces.IClientEventsContainerListener (Runtime class __bases__)
- events_containers.common.containers.events.ContainersListener — INHERITS → events_handler.EventsHandler (Runtime class __bases__)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer._createContextEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer._createCoreIntegration (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer._createEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer._createEventsDebugger (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer._createSynchronousEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer._createUnsafeEvent (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer.attachCoreEvents (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer.clear (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer.debugEvents (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — DECLARES_METHOD → events_containers.common.containers.events.EventsContainer.destroy (Runtime class dictionary)
- events_containers.common.containers.events.EventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.events.EventsDebugger — DECLARES_METHOD → events_containers.common.containers.events.EventsDebugger._buildDebugString (Runtime class dictionary)
- events_containers.common.containers.events.EventsDebugger — DECLARES_METHOD → events_containers.common.containers.events.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.common.containers.events.EventsDebugger — DECLARES_METHOD → events_containers.common.containers.events.EventsDebugger._iterEventNames (Runtime class dictionary)
- events_containers.common.containers.events.EventsDebugger — DECLARES_METHOD → events_containers.common.containers.events.EventsDebugger._shouldHandle (Runtime class dictionary)
- events_containers.common.containers.events.EventsDebugger — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.events.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.IClientEventsContainer.attachCFGEvents (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.IClientEventsContainer.debugEvents (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.IClientEventsContainer.destroy (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.IClientEventsContainer.lateSubscribe (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer — DECLARES_METHOD → events_containers.common.containers.events.IClientEventsContainer.unsubscribe (Runtime class dictionary)
- events_containers.common.containers.events.IClientEventsContainer — DECLARES_PROPERTY → events_containers.common.containers.events.IClientEventsContainer.hasListeners (Runtime property descriptor)
- events_containers.common.containers.events.IClientEventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- events_containers.common.containers.events.LateEvent — DECLARES_METHOD → events_containers.common.containers.events.LateEvent.clear (Runtime class dictionary)
- events_containers.common.containers.events.LateEvent — DECLARES_METHOD → events_containers.common.containers.events.LateEvent.lateAdd (Runtime class dictionary)
- events_containers.common.containers.events.LateEvent — INHERITS → Event.SafeEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:25Z | runtime_introspection | Read-only REPL inventory: 41 symbols and 42 relationships.
