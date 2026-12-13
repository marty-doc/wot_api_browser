# vehicles.entities runtime API

- Module: vehicles.entities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:36Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### vehicles.entities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ShotParams", 
    "absolute_import", 
    "vehicle_events", 
    "vehicle_models", 
    "vehicle_trackers"
  ]
}

### vehicles.entities.ShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "gunIndexDelayed", 
    "predictShooting", 
    "shellKindIdx", 
    "sourceID"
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

- vehicles.entities.ShotParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities — IMPORTS → vehicles.entities.vehicle_events (Runtime module namespace reference)
- vehicles.entities — IMPORTS → vehicles.entities.vehicle_models (Runtime module namespace reference)
- vehicles.entities — IMPORTS → vehicles.entities.vehicle_trackers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:36Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 4 relationships.
