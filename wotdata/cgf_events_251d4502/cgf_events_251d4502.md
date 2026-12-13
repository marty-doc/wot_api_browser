# cgf_events runtime API

- Module: cgf_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:30Z
- Symbols: 1
- Resources: 0

## Runtime symbols

### cgf_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "gun_events", 
    "mechanics_events", 
    "shot_event"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- cgf_events — IMPORTS → cgf_events.gun_events (Runtime module namespace reference)
- cgf_events — IMPORTS → cgf_events.mechanics_events (Runtime module namespace reference)
- cgf_events — IMPORTS → cgf_events.shot_event (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:30Z | runtime_introspection | Read-only REPL inventory: 1 symbols and 3 relationships.
