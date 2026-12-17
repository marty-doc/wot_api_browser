# vehicles.mechanics.common.mechanic_interfaces runtime API

- Module: vehicles.mechanics.common.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:37Z
- Symbols: 9
- Resources: 0

## Runtime symbols

### vehicles.mechanics.common.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IMechanicComponent", 
    "IMechanicComponentLogic", 
    "IMechanicWithVariants", 
    "IVehicleSlotComponent", 
    "absolute_import", 
    "typing"
  ]
}

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "isValid", 
    "vehicleMechanicKey"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

### vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

### vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mechanicVariant"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants.mechanicVariant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants"
}

### vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getVehicleSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_interfaces.py", 
    "first_line": 13, 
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

- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants — DECLARES_PROPERTY → vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants.mechanicVariant (Runtime property descriptor)
- vehicles.mechanics.common.mechanic_interfaces.IMechanicWithVariants — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent — DECLARES_METHOD → vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.mechanics.common.mechanic_interfaces.IVehicleSlotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.common.mechanic_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:37Z | runtime_introspection | Read-only REPL inventory: 9 symbols and 10 relationships.
