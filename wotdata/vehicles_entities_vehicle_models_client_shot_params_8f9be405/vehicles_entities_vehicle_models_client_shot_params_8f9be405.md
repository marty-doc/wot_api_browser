# vehicles.entities.vehicle_models.client_shot_params runtime API

- Module: vehicles.entities.vehicle_models.client_shot_params
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:36Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### vehicles.entities.vehicle_models.client_shot_params

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ShotParams", 
    "absolute_import", 
    "reprSlots", 
    "typing"
  ]
}

### vehicles.entities.vehicle_models.client_shot_params.ShotParams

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

### vehicles.entities.vehicle_models.client_shot_params.reprSlots

- Kind: function
- Signature: (self)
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

- vehicles.entities.vehicle_models.client_shot_params.ShotParams — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.entities.vehicle_models.client_shot_params — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:36Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
