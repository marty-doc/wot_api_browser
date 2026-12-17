# advent_calendar.gui.shared.events runtime API

- Module: advent_calendar.gui.shared.events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:00Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### advent_calendar.gui.shared.events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AdventCalendarEvent", 
    "HasCtxEvent", 
    "absolute_import"
  ]
}

### advent_calendar.gui.shared.events.AdventCalendarEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CHANGE_BLUR_STATUS", 
    "INTRO_CLOSE_STARTED", 
    "PROGRESSION_REWARD_VIEWED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### advent_calendar.gui.shared.events.HasCtxEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar.gui.shared.events.AdventCalendarEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- advent_calendar.gui.shared.events.HasCtxEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:00Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
