# vehicles.components.component_interfaces runtime API

- Module: vehicles.components.component_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:34Z
- Symbols: 18
- Resources: 0

## Runtime symbols

### vehicles.components.component_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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
  "attribute_count": 10, 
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
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.component_interfaces.GunInstallationSlot.getPartSlotNameByIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.component_interfaces.GunInstallationSlot.getSlotPrefabs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "styleName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### vehicles.components.component_interfaces.GunInstallationSlot.isMainInstallationIndex

- Kind: method
- Signature: (cls, installationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.GunInstallationSlot", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "installationIndex"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/components/gun_installation_components.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "attribute_count": 2, 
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
  "owner_class": "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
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

### vehicles.components.component_interfaces.IVehicleGunSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.IVehicleGunSlotComponent", 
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

### vehicles.components.component_interfaces.IVehicleSlotComponent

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

### vehicles.components.component_interfaces.IVehicleSlotComponent.getVehicleSlotName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.IVehicleSlotComponent", 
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

### vehicles.components.component_interfaces.ReprInjector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "vehicles.components.component_interfaces.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### vehicles.components.component_interfaces.ReprInjector.withParent

- Kind: method
- Signature: (cls, *argNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "vehicles.components.component_interfaces.ReprInjector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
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

- 2026-12-17T13:14:34Z | runtime_introspection | Read-only REPL inventory: 18 symbols and 16 relationships.
