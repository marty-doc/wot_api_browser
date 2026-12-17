# vehicle_hierarchy runtime API

- Module: vehicle_hierarchy
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:14:13Z
- Symbols: 5
- Resources: 0

## Runtime symbols

### vehicle_hierarchy

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "NetworkVehicleHierarchyMappingComponent", 
    "ReparentToRootOnHierarchyDestroy", 
    "createClientVehicleHierarchy", 
    "removeClientVehicleHierarchy"
  ]
}

### vehicle_hierarchy.NetworkVehicleHierarchyMappingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_hierarchy.ReparentToRootOnHierarchyDestroy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "CGF.IComponent"
  ]
}

### vehicle_hierarchy.createClientVehicleHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createClientVehicleHierarchy(arg0: cgf::GameObject, arg1: Slot2NetworkID, arg2: bool) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createClientVehicleHierarchy(arg0: cgf::GameObject, arg1: Slot2NetworkID, arg2: bool) -> bool\n", 
    "kind": "native_callable"
  }
}

### vehicle_hierarchy.removeClientVehicleHierarchy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

removeClientVehicleHierarchy(arg0: cgf::GameObject) -> bool


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "removeClientVehicleHierarchy(arg0: cgf::GameObject) -> bool\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- vehicle_hierarchy.NetworkVehicleHierarchyMappingComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- vehicle_hierarchy.ReparentToRootOnHierarchyDestroy — INHERITS → CGF.IComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:14:13Z | runtime_introspection | Read-only REPL inventory: 5 symbols and 2 relationships.
