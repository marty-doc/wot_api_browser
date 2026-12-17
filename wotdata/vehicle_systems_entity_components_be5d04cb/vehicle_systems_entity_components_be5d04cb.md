# vehicle_systems.entity_components runtime API

- Module: vehicle_systems.entity_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:23Z
- Symbols: 2
- Resources: 0

## Runtime symbols

### vehicle_systems.entity_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "VehicleComponent", 
    "battle_abilities_component"
  ]
}

### vehicle_systems.entity_components.VehicleComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.entity_components.VehicleComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.entity_components — IMPORTS → vehicle_systems.entity_components.battle_abilities_component (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:23Z | runtime_introspection | Read-only REPL inventory: 2 symbols and 2 relationships.
