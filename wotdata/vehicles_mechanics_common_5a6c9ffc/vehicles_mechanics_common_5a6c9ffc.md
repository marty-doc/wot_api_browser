# vehicles.mechanics.common runtime API

- Module: vehicles.mechanics.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:37Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### vehicles.mechanics.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "IMechanicComponent", 
    "IMechanicComponentLogic", 
    "IMechanicWithVariants", 
    "MechanicParamsWithVariants", 
    "absolute_import", 
    "mechanic_interfaces", 
    "mechanic_models"
  ]
}

### vehicles.mechanics.common.IMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### vehicles.mechanics.common.IMechanicComponentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.common.IMechanicComponentLogic.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.IMechanicComponentLogic"
}

### vehicles.mechanics.common.IMechanicComponentLogic.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.IMechanicComponentLogic"
}

### vehicles.mechanics.common.IMechanicWithVariants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.common.IMechanicWithVariants.mechanicVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.IMechanicWithVariants"
}

### vehicles.mechanics.common.MechanicParamsWithVariants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
  ]
}

### vehicles.mechanics.common.MechanicParamsWithVariants.mechanicVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.MechanicParamsWithVariants"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.mechanics.common.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.common.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.common.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.common.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- vehicles.mechanics.common.IMechanicComponentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.mechanics.common.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- vehicles.mechanics.common.IMechanicWithVariants — DECLARES_PROPERTY → vehicles.mechanics.common.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.IMechanicWithVariants — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.MechanicParamsWithVariants — DECLARES_PROPERTY → vehicles.mechanics.common.MechanicParamsWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.MechanicParamsWithVariants — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants (Runtime class __bases__)
- vehicles.mechanics.common — IMPORTS → vehicles.mechanics.common.mechanic_interfaces (Runtime module namespace reference)
- vehicles.mechanics.common — IMPORTS → vehicles.mechanics.common.mechanic_models (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:37Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 11 relationships.
