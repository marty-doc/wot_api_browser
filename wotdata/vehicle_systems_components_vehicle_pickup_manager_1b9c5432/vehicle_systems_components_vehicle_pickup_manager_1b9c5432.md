# vehicle_systems.components.vehicle_pickup_manager runtime API

- Module: vehicle_systems.components.vehicle_pickup_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:20Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### vehicle_systems.components.vehicle_pickup_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CGF", 
    "Math", 
    "VehiclePickupComponent", 
    "VehiclePickupSystem", 
    "absolute_import", 
    "math"
  ]
}

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent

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

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent.appearance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent"
}

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "PickupActivated", 
    "Reactions", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicle_systems/components/vehicle_pickup_manager.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent — DECLARES_PROPERTY → vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent.appearance (Runtime property descriptor)
- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem — DECLARES_METHOD → vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem.update (Runtime class dictionary)
- vehicle_systems.components.vehicle_pickup_manager.VehiclePickupSystem — INHERITS → CGF.System (Runtime class __bases__)
- vehicle_systems.components.vehicle_pickup_manager — IMPORTS → CGF (Runtime module namespace reference)
- vehicle_systems.components.vehicle_pickup_manager — IMPORTS → Math (Runtime module namespace reference)
- vehicle_systems.components.vehicle_pickup_manager — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:20Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 7 relationships.
