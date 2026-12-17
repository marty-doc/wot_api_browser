# vehicles.mechanics.gun_mechanics.common.mechanic_interfaces runtime API

- Module: vehicles.mechanics.gun_mechanics.common.mechanic_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:42Z
- Symbols: 8
- Resources: 0

## Runtime symbols

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "IGunMechanicComponent", 
    "IMechanicComponentLogic", 
    "IVehicleGunSlotComponent", 
    "absolute_import"
  ]
}

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
    "vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
  ]
}

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic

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

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic"
}

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getGunInstallationIndex", 
    "getVehicleSlotName"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent"
  ]
}

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_interfaces.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/components/component_interfaces.py", 
    "first_line": 24, 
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

- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent — INHERITS → vehicles.components.component_interfaces.IVehicleGunSlotComponent (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IGunMechanicComponent — INHERITS → vehicles.mechanics.common.mechanic_interfaces.IMechanicComponentLogic (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.isValid (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic — DECLARES_PROPERTY → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic.vehicleMechanicKey (Runtime property descriptor)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IMechanicComponentLogic — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent — DECLARES_METHOD → vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.mechanics.gun_mechanics.common.mechanic_interfaces.IVehicleGunSlotComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:42Z | runtime_introspection | Read-only REPL inventory: 8 symbols and 8 relationships.
