# gui.impl.lobby.hangar.base.hangar_interfaces runtime API

- Module: gui.impl.lobby.hangar.base.hangar_interfaces
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:59:07Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.base.hangar_interfaces

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IAccountStyles", 
    "IVehicleFilter", 
    "RequestCriteria", 
    "absolute_import", 
    "typing"
  ]
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "criteria", 
    "destroy", 
    "initialize", 
    "onDiff", 
    "vehicles"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.criteria

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.vehicles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "conditions", 
    "getConditions", 
    "getIntCDProtector", 
    "lookInInventory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.conditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getIntCDProtector

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

### gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.lookInInventory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles — DECLARES_METHOD → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.hangar_interfaces.IAccountStyles — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter — DECLARES_METHOD → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.destroy (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter — DECLARES_METHOD → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.criteria (Runtime property descriptor)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter.vehicles (Runtime property descriptor)
- gui.impl.lobby.hangar.base.hangar_interfaces.IVehicleFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getConditions (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.getIntCDProtector (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria — DECLARES_METHOD → gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.lookInInventory (Runtime class dictionary)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria — DECLARES_PROPERTY → gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria.conditions (Runtime property descriptor)
- gui.impl.lobby.hangar.base.hangar_interfaces.RequestCriteria — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.base.hangar_interfaces — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:59:07Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
