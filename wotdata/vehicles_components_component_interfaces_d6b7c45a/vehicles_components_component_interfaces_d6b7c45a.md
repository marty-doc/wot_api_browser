# vehicles.components.component_interfaces runtime API

- Module: vehicles.components.component_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:35Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### vehicles.components.component_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPOSITION_ROOT_SLOT_NAME", 
    "DEFAULT_GUN_INSTALLATION_INDEX", 
    "GunInstallationSlot", 
    "IVehicleGunSlotComponent", 
    "IVehicleSlotComponent", 
    "ReprInjector", 
    "absolute_import"
  ]
}

### vehicles.components.component_interfaces.DEFAULT_GUN_INSTALLATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### vehicles.components.component_interfaces.GunInstallationSlot

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_GunInstallationSlot__collectObjectSlots", 
    "_GunInstallationSlot__objectSlots", 
    "getPartSlotNameByIndex", 
    "getSlotPrefabs", 
    "gun", 
    "installationIndex", 
    "isMainInstallation", 
    "isMainInstallationIndex", 
    "objectSlots", 
    "partSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.components.component_interfaces.GunInstallationSlot._GunInstallationSlot__collectObjectSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

### vehicles.components.component_interfaces.GunInstallationSlot.getPartSlotNameByIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

### vehicles.components.component_interfaces.GunInstallationSlot.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

### vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

### vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallationIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

### vehicles.components.component_interfaces.GunInstallationSlot.objectSlots

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

### vehicles.components.component_interfaces.GunInstallationSlot.partSlotName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot"
}

### vehicles.components.component_interfaces.IVehicleGunSlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getGunInstallationIndex", 
    "getVehicleSlotName"
  ], 
  "bases": [
    "vehicles.components.component_interfaces.IVehicleSlotComponent"
  ]
}

### vehicles.components.component_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
}

### vehicles.components.component_interfaces.IVehicleGunSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.IVehicleGunSlotComponent"
}

### vehicles.components.component_interfaces.IVehicleSlotComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehicleSlotName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.components.component_interfaces.IVehicleSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.IVehicleSlotComponent"
}

### vehicles.components.component_interfaces.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### vehicles.components.component_interfaces.ReprInjector.simple

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.ReprInjector"
}

### vehicles.components.component_interfaces.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.ReprInjector"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicles.components.component_interfaces.GunInstallationSlot — DECLARES_METHOD → vehicles.components.component_interfaces.GunInstallationSlot._GunInstallationSlot__collectObjectSlots (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot — DECLARES_METHOD → vehicles.components.component_interfaces.GunInstallationSlot.getPartSlotNameByIndex (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot — DECLARES_METHOD → vehicles.components.component_interfaces.GunInstallationSlot.getSlotPrefabs (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot — DECLARES_METHOD → vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallation (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot — DECLARES_METHOD → vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallationIndex (Runtime class dictionary)
- vehicles.components.component_interfaces.GunInstallationSlot — DECLARES_PROPERTY → vehicles.components.component_interfaces.GunInstallationSlot.objectSlots (Runtime property descriptor)
- vehicles.components.component_interfaces.GunInstallationSlot — DECLARES_PROPERTY → vehicles.components.component_interfaces.GunInstallationSlot.partSlotName (Runtime property descriptor)
- vehicles.components.component_interfaces.GunInstallationSlot — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.components.component_interfaces.IVehicleGunSlotComponent — DECLARES_METHOD → vehicles.components.component_interfaces.IVehicleGunSlotComponent.getGunInstallationIndex (Runtime class dictionary)
- vehicles.components.component_interfaces.IVehicleGunSlotComponent — DECLARES_METHOD → vehicles.components.component_interfaces.IVehicleGunSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.components.component_interfaces.IVehicleGunSlotComponent — INHERITS → vehicles.components.component_interfaces.IVehicleSlotComponent (Runtime class __bases__)
- vehicles.components.component_interfaces.IVehicleSlotComponent — DECLARES_METHOD → vehicles.components.component_interfaces.IVehicleSlotComponent.getVehicleSlotName (Runtime class dictionary)
- vehicles.components.component_interfaces.IVehicleSlotComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- vehicles.components.component_interfaces.ReprInjector — DECLARES_METHOD → vehicles.components.component_interfaces.ReprInjector.simple (Runtime class dictionary)
- vehicles.components.component_interfaces.ReprInjector — DECLARES_METHOD → vehicles.components.component_interfaces.ReprInjector.withParent (Runtime class dictionary)
- vehicles.components.component_interfaces.ReprInjector — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:35Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
