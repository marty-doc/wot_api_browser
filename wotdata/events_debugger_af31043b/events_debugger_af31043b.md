# events_debugger runtime API

- Module: events_debugger
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:12Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### events_debugger

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EventsDebugger", 
    "LOG_DEBUG_DEV", 
    "_iterEventNames", 
    "absolute_import"
  ]
}

### events_debugger.EventsDebugger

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

### events_debugger.EventsDebugger._buildDebugString

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_debugger.EventsDebugger"
}

### events_debugger.EventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_debugger.EventsDebugger"
}

### events_debugger.EventsDebugger._iterEventNames

- Kind: method
- Signature: (self, events)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_debugger.EventsDebugger"
}

### events_debugger.EventsDebugger._shouldHandle

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_debugger.EventsDebugger"
}

### events_debugger.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### events_debugger._iterEventNames

- Kind: function
- Signature: (events)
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

- events_debugger.EventsDebugger — DECLARES_METHOD → events_debugger.EventsDebugger._buildDebugString (Runtime class dictionary)
- events_debugger.EventsDebugger — DECLARES_METHOD → events_debugger.EventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_debugger.EventsDebugger — DECLARES_METHOD → events_debugger.EventsDebugger._iterEventNames (Runtime class dictionary)
- events_debugger.EventsDebugger — DECLARES_METHOD → events_debugger.EventsDebugger._shouldHandle (Runtime class dictionary)
- events_debugger.EventsDebugger — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:26Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 5 relationships.
