# gui.shared.event_bus runtime API

- Module: gui.shared.event_bus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:00Z
- Symbols: 29
- Resources: 0

## Runtime symbols

### gui.shared.event_bus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "AsyncReturn", 
    "EVENT_BUS_SCOPE", 
    "EventBus", 
    "EventPriority", 
    "LOG_CURRENT_EXCEPTION", 
    "SharedEvent", 
    "SharedEventType", 
    "_PriorityQueue", 
    "_logger", 
    "absolute_import", 
    "adisp_process", 
    "await_callback", 
    "defaultdict", 
    "functools", 
    "heapq", 
    "isAsync", 
    "isWgAsync", 
    "logging", 
    "safeExecute", 
    "viewvalues", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.shared.event_bus.AsyncReturn

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

### gui.shared.event_bus.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_bus.EventBus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_EventBus__handlers", 
    "_EventBus__restrictions", 
    "_EventBus__verify", 
    "_EventBus__verifyAsyncProcess", 
    "addListener", 
    "addRestriction", 
    "clear", 
    "handleEvent", 
    "removeListener", 
    "removeRestriction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_bus.EventBus._EventBus__verify

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventBus._EventBus__verifyAsyncProcess

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventBus.addListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventBus.addRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventBus.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventBus.handleEvent

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventBus.removeListener

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventBus.removeRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus.EventBus"
}

### gui.shared.event_bus.EventPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_bus.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.SharedEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_bus.SharedEventType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_bus._PriorityQueue

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "add", 
    "remove"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.event_bus._PriorityQueue.add

- Kind: method
- Signature: (self, item, priority)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus._PriorityQueue"
}

### gui.shared.event_bus._PriorityQueue.remove

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.event_bus._PriorityQueue"
}

### gui.shared.event_bus._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.event_bus.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.event_bus.isAsync

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.isWgAsync

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.safeExecute

- Kind: function
- Signature: (function)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.event_bus.wg_await

- Kind: function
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

- gui.shared.event_bus.AsyncReturn — INHERITS → exceptions.StopIteration (Runtime class __bases__)
- gui.shared.event_bus.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus._EventBus__verify (Runtime class dictionary)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus._EventBus__verifyAsyncProcess (Runtime class dictionary)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus.addListener (Runtime class dictionary)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus.addRestriction (Runtime class dictionary)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus.clear (Runtime class dictionary)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus.handleEvent (Runtime class dictionary)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus.removeListener (Runtime class dictionary)
- gui.shared.event_bus.EventBus — DECLARES_METHOD → gui.shared.event_bus.EventBus.removeRestriction (Runtime class dictionary)
- gui.shared.event_bus.EventBus — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.EventPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.SharedEventType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus._PriorityQueue — DECLARES_METHOD → gui.shared.event_bus._PriorityQueue.add (Runtime class dictionary)
- gui.shared.event_bus._PriorityQueue — DECLARES_METHOD → gui.shared.event_bus._PriorityQueue.remove (Runtime class dictionary)
- gui.shared.event_bus._PriorityQueue — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.event_bus.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.event_bus — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.event_bus — IMPORTS → functools (Runtime module namespace reference)
- gui.shared.event_bus — IMPORTS → heapq (Runtime module namespace reference)
- gui.shared.event_bus — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:00Z | runtime_introspection | Read-only REPL inventory: 29 symbols and 22 relationships.
