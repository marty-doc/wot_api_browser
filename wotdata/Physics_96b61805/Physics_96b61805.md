# Physics runtime API

- Module: Physics
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:35Z
- Symbols: 16
- Resources: 0

## Runtime symbols

### Physics

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BoxColliderDesc", 
    "CameraCollideComponent", 
    "CollidersComponent", 
    "CollisionResolveType", 
    "CylinderColliderDesc", 
    "DynamicCollisionLinker", 
    "MeshColliderDesc", 
    "PhysicalDebrisSpawnerComponent", 
    "PrimitiveColliderDesc", 
    "SphereColliderDesc"
  ]
}

### Physics.BoxColliderDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Physics.PrimitiveColliderDesc"
  ]
}

### Physics.CameraCollideComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isColliding"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Physics.CameraCollideComponent.isColliding

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Physics.CameraCollideComponent"
}

### Physics.CollidersComponent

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

### Physics.CollisionResolveType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  KILL_AND_DESTROY

  KILL_AND_FREEZE

  KILL_AND_PUSH_OUT

  PUSH_OUT

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "KILL_AND_DESTROY", 
    "KILL_AND_FREEZE", 
    "KILL_AND_PUSH_OUT", 
    "PUSH_OUT", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Physics.CollisionResolveType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Physics.CollisionResolveType"
}

### Physics.CylinderColliderDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Physics.PrimitiveColliderDesc"
  ]
}

### Physics.DynamicCollisionLinker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "collisionPartIndexes"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Physics.DynamicCollisionLinker.collisionPartIndexes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Physics.DynamicCollisionLinker"
}

### Physics.MeshColliderDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Physics.PrimitiveColliderDesc"
  ]
}

### Physics.PhysicalDebrisSpawnerComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "removeDebris", 
    "spawnDebris"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### Physics.PhysicalDebrisSpawnerComponent.removeDebris

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

removeDebris(self: Physics.PhysicalDebrisSpawnerComponent) -> None


Attributes JSON:
{
  "owner_class": "Physics.PhysicalDebrisSpawnerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "removeDebris(self: Physics.PhysicalDebrisSpawnerComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Physics.PhysicalDebrisSpawnerComponent.spawnDebris

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

spawnDebris(self: Physics.PhysicalDebrisSpawnerComponent) -> None


Attributes JSON:
{
  "owner_class": "Physics.PhysicalDebrisSpawnerComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "spawnDebris(self: Physics.PhysicalDebrisSpawnerComponent) -> None\n", 
    "kind": "native_callable"
  }
}

### Physics.PrimitiveColliderDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Physics.SphereColliderDesc

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Physics.PrimitiveColliderDesc"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Physics.BoxColliderDesc — INHERITS → Physics.PrimitiveColliderDesc (Runtime class __bases__)
- Physics.CameraCollideComponent — DECLARES_PROPERTY → Physics.CameraCollideComponent.isColliding (Runtime property descriptor)
- Physics.CameraCollideComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Physics.CollidersComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Physics.CollisionResolveType — DECLARES_PROPERTY → Physics.CollisionResolveType.name (Runtime property descriptor)
- Physics.CollisionResolveType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Physics.CylinderColliderDesc — INHERITS → Physics.PrimitiveColliderDesc (Runtime class __bases__)
- Physics.DynamicCollisionLinker — DECLARES_PROPERTY → Physics.DynamicCollisionLinker.collisionPartIndexes (Runtime property descriptor)
- Physics.DynamicCollisionLinker — INHERITS → CGF.IComponent (Runtime class __bases__)
- Physics.MeshColliderDesc — INHERITS → Physics.PrimitiveColliderDesc (Runtime class __bases__)
- Physics.PhysicalDebrisSpawnerComponent — DECLARES_METHOD → Physics.PhysicalDebrisSpawnerComponent.removeDebris (Runtime class dictionary)
- Physics.PhysicalDebrisSpawnerComponent — DECLARES_METHOD → Physics.PhysicalDebrisSpawnerComponent.spawnDebris (Runtime class dictionary)
- Physics.PhysicalDebrisSpawnerComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- Physics.PrimitiveColliderDesc — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Physics.SphereColliderDesc — INHERITS → Physics.PrimitiveColliderDesc (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:35Z | runtime_introspection | Read-only REPL inventory: 16 symbols and 15 relationships.
