# vehicle_systems.components.vehicle_pickup_component runtime API

- Module: vehicle_systems.components.vehicle_pickup_component
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:20Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_pickup_component

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "VehiclePickupComponent"
  ]
}

### vehicle_systems.components.vehicle_pickup_component.VehiclePickupComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "MAX_ANGLE_DEVIATION", 
    "MAX_LIFETIME", 
    "appearance"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicle_systems.components.vehicle_pickup_component.VehiclePickupComponent.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_pickup_component.VehiclePickupComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.components.vehicle_pickup_component.VehiclePickupComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_pickup_component.VehiclePickupComponent.appearance (Runtime property descriptor)
- vehicle_systems.components.vehicle_pickup_component.VehiclePickupComponent — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:20Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 2 relationships.
