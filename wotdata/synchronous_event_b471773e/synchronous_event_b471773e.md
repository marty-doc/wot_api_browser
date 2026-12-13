# synchronous_event runtime API

- Module: synchronous_event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:51Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### synchronous_event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "SynchronousEvent", 
    "absolute_import", 
    "forwardAsFuture", 
    "wg_async", 
    "wg_await"
  ]
}

### synchronous_event.Event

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

### synchronous_event.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "synchronous_event.Event"
}

### synchronous_event.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### synchronous_event.SynchronousEvent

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

### synchronous_event.forwardAsFuture

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### synchronous_event.wg_async

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### synchronous_event.wg_await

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

- synchronous_event.Event — DECLARES_METHOD → synchronous_event.Event.clear (Runtime class dictionary)
- synchronous_event.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- synchronous_event.SynchronousEvent — INHERITS → Event.Event (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:51Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 3 relationships.
