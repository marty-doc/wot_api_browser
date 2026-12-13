# cgf_events.shot_event runtime API

- Module: cgf_events.shot_event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:31Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### cgf_events.shot_event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CGF", 
    "absolute_import", 
    "game_events", 
    "postVehicleShotEvent"
  ]
}

### cgf_events.shot_event.postVehicleShotEvent

- Kind: function
- Signature: (entityGo, gunGO, gunIndex, shellType)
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

- cgf_events.shot_event — IMPORTS → CGF (Runtime module namespace reference)
- cgf_events.shot_event — IMPORTS → cgf_modules.game_events (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:31Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
