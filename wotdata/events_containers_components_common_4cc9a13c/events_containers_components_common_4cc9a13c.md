# events_containers.components.common runtime API

- Module: events_containers.components.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:26Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### events_containers.components.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ClientComponentEventsDebugger", 
    "absolute_import", 
    "events"
  ]
}

### events_containers.components.common.ClientComponentEventsDebugger

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_EVENTS_DEBUG_PREFIX", 
    "_getDebugPrefix"
  ], 
  "bases": [
    "events_containers.common.containers.events.ClientEventsContainerDebugger"
  ]
}

### events_containers.components.common.ClientComponentEventsDebugger._getDebugPrefix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "events_containers.components.common.ClientComponentEventsDebugger"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- events_containers.components.common.ClientComponentEventsDebugger — DECLARES_METHOD → events_containers.components.common.ClientComponentEventsDebugger._getDebugPrefix (Runtime class dictionary)
- events_containers.components.common.ClientComponentEventsDebugger — INHERITS → events_containers.common.containers.events.ClientEventsContainerDebugger (Runtime class __bases__)
- events_containers.components.common — IMPORTS → events_containers.components.common.events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:26Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 3 relationships.
