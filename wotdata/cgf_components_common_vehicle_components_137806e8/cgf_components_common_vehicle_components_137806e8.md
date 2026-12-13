# cgf_components_common.vehicle_components runtime API

- Module: cgf_components_common.vehicle_components
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:30Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### cgf_components_common.vehicle_components

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CGF", 
    "ComponentProperty", 
    "Triggers", 
    "VehicleDamageLoggerComponent", 
    "VehicleDestroyingComponent", 
    "VehicleSequenceParamsAttachedComponent", 
    "absolute_import", 
    "registerComponent"
  ]
}

### cgf_components_common.vehicle_components.ComponentProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "applyIndex", 
    "index", 
    "metadata", 
    "name", 
    "ownerName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.vehicle_components.ComponentProperty.applyIndex

- Kind: method
- Signature: (self, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

### cgf_components_common.vehicle_components.ComponentProperty.index

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

### cgf_components_common.vehicle_components.ComponentProperty.metadata

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

### cgf_components_common.vehicle_components.ComponentProperty.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

### cgf_components_common.vehicle_components.ComponentProperty.ownerName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "cgf_components_common.vehicle_components.ComponentProperty"
}

### cgf_components_common.vehicle_components.VehicleDamageLoggerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.vehicle_components.VehicleDestroyingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle", 
    "trigger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.vehicle_components.VehicleSequenceParamsAttachedComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "domain", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### cgf_components_common.vehicle_components.registerComponent

- Kind: function
- Signature: (cls)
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

- cgf_components_common.vehicle_components.ComponentProperty — DECLARES_METHOD → cgf_components_common.vehicle_components.ComponentProperty.applyIndex (Runtime class dictionary)
- cgf_components_common.vehicle_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_components.ComponentProperty.index (Runtime property descriptor)
- cgf_components_common.vehicle_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_components.ComponentProperty.metadata (Runtime property descriptor)
- cgf_components_common.vehicle_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_components.ComponentProperty.name (Runtime property descriptor)
- cgf_components_common.vehicle_components.ComponentProperty — DECLARES_PROPERTY → cgf_components_common.vehicle_components.ComponentProperty.ownerName (Runtime property descriptor)
- cgf_components_common.vehicle_components.ComponentProperty — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components.VehicleDamageLoggerComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components.VehicleDestroyingComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components.VehicleSequenceParamsAttachedComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- cgf_components_common.vehicle_components — IMPORTS → CGF (Runtime module namespace reference)
- cgf_components_common.vehicle_components — IMPORTS → Triggers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:30Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 11 relationships.
