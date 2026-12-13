# gui.impl.lobby.container_views.base.events runtime API

- Module: gui.impl.lobby.container_views.base.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:28Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### gui.impl.lobby.container_views.base.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ComponentEventsBase", 
    "ComponentEventsDebugger", 
    "ContainerLifecycleEvents", 
    "ContainerLifecycleEventsDebugger", 
    "Event", 
    "EventsContainer", 
    "EventsDebugger", 
    "EventsProviderSourceProxy", 
    "LOG_DEBUG_DEV", 
    "partial"
  ]
}

### gui.impl.lobby.container_views.base.events.ComponentEventsBase

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.container_views.base.events.ComponentEventsBase.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
}

### gui.impl.lobby.container_views.base.events.ComponentEventsBase.events

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.ComponentEventsBase"
}

### gui.impl.lobby.container_views.base.events.ComponentEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDebugPrefix"
  ], 
  "bases": [
    "gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger"
  ]
}

### gui.impl.lobby.container_views.base.events.ComponentEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.ComponentEventsDebugger"
}

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "debugEvents", 
    "events"
  ], 
  "bases": [
    "events_container.EventsContainer"
  ]
}

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents"
}

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.events

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents"
}

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDebugPrefix", 
    "_logEvent"
  ], 
  "bases": [
    "events_debugger.EventsDebugger"
  ]
}

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger"
}

### gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._logEvent

- Kind: method
- Signature: (self, event, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger"
}

### gui.impl.lobby.container_views.base.events.Event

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

### gui.impl.lobby.container_views.base.events.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.Event"
}

### gui.impl.lobby.container_views.base.events.EventsContainer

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

### gui.impl.lobby.container_views.base.events.EventsContainer._createContextEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer._createCoreIntegration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer._createEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer._createEventsDebugger

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer._createSynchronousEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer._createUnsafeEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer.attachCoreEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer.debugEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsContainer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsContainer"
}

### gui.impl.lobby.container_views.base.events.EventsDebugger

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

### gui.impl.lobby.container_views.base.events.EventsDebugger._buildDebugString

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

### gui.impl.lobby.container_views.base.events.EventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

### gui.impl.lobby.container_views.base.events.EventsDebugger._iterEventNames

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

### gui.impl.lobby.container_views.base.events.EventsDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsDebugger"
}

### gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_proxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy._proxy

- Kind: method
- Signature: (self, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy"
}

### gui.impl.lobby.container_views.base.events.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.container_views.base.events.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.container_views.base.events.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.ComponentEventsBase.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ComponentEventsBase — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.ComponentEventsBase.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ComponentEventsBase — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ComponentEventsDebugger — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.ComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ComponentEventsDebugger — INHERITS → gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._getDebugPrefix (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger._logEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEventsDebugger — INHERITS → events_debugger.EventsDebugger (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents.events (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.ContainerLifecycleEvents — INHERITS → events_container.EventsContainer (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer._createContextEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer._createCoreIntegration (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer._createEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer._createEventsDebugger (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer._createSynchronousEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer._createUnsafeEvent (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer.attachCoreEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer.clear (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer.debugEvents (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsContainer.destroy (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.EventsDebugger — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsDebugger._buildDebugString (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsDebugger — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsDebugger — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsDebugger._iterEventNames (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsDebugger — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsDebugger._shouldHandle (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsDebugger — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy._proxy (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.EventsProviderSourceProxy — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.Event — DECLARES_METHOD → gui.impl.lobby.container_views.base.events.Event.clear (Runtime class dictionary)
- gui.impl.lobby.container_views.base.events.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.container_views.base.events.partial — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:55:26Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 32 relationships.
