# gui.lobby_state_machine.events runtime API

- Module: gui.lobby_state_machine.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:20Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.lobby_state_machine.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "NavigationEvent", 
    "SharedEvent", 
    "_BackNavigationEvent", 
    "_BackNavigationGeneratedNavigationEvent", 
    "_NonViewClosingBackNavigationEvent", 
    "_StopEvent", 
    "absolute_import"
  ]
}

### gui.lobby_state_machine.events.NavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent", 
    "frameworks_common.state_machine.events.StateEvent"
  ]
}

### gui.lobby_state_machine.events.SharedEvent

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

### gui.lobby_state_machine.events._BackNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.lobby_state_machine.events._BackNavigationGeneratedNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

### gui.lobby_state_machine.events._NonViewClosingBackNavigationEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "EVENT_ID"
  ], 
  "bases": [
    "gui.lobby_state_machine.events._BackNavigationEvent"
  ]
}

### gui.lobby_state_machine.events._StopEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.events.NavigationEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.lobby_state_machine.events.NavigationEvent — INHERITS → frameworks_common.state_machine.events.StateEvent (Runtime class __bases__)
- gui.lobby_state_machine.events.NavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.events.SharedEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.lobby_state_machine.events._BackNavigationEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.lobby_state_machine.events._BackNavigationGeneratedNavigationEvent — INHERITS → gui.shared.events.NavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.events._NonViewClosingBackNavigationEvent — INHERITS → gui.lobby_state_machine.events._BackNavigationEvent (Runtime class __bases__)
- gui.lobby_state_machine.events._StopEvent — INHERITS → gui.shared.events.NavigationEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:20Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 7 relationships.
