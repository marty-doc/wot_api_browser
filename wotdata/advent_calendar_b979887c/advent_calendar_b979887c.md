# advent_calendar runtime API

- Module: advent_calendar
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:53Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### advent_calendar

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "gui", 
    "helpers", 
    "messenger", 
    "notification", 
    "skeletons"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- advent_calendar — IMPORTS → advent_calendar.gui (Runtime module namespace reference)
- advent_calendar — IMPORTS → advent_calendar.helpers (Runtime module namespace reference)
- advent_calendar — IMPORTS → advent_calendar.messenger (Runtime module namespace reference)
- advent_calendar — IMPORTS → advent_calendar.notification (Runtime module namespace reference)
- advent_calendar — IMPORTS → advent_calendar.skeletons (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:14Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 5 relationships.
