# DamageComponents runtime API

- Module: DamageComponents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:57Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### DamageComponents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ABSOLUTE_VALUE", 
    "DamageOnCollisionComponent", 
    "DamageType", 
    "DamageZoneComponent", 
    "DamageZoneType", 
    "FIRE_DAMAGE_ZONE", 
    "KillResolveType", 
    "PERCENTS"
  ]
}

### DamageComponents.DamageOnCollisionComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "cameraName", 
    "destroyingTime", 
    "isDestroying", 
    "isOnBodyCollision", 
    "isOnSimulationObjectCollision", 
    "isOnVehicleCollision", 
    "killResolveType", 
    "killSpeed", 
    "shouldDestroy", 
    "subscriptionTime"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### DamageComponents.DamageOnCollisionComponent.cameraName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.destroyingTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.isDestroying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.isOnBodyCollision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.isOnSimulationObjectCollision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.isOnVehicleCollision

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.killResolveType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.killSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageOnCollisionComponent.shouldDestroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

shouldDestroy(self: DamageComponents.DamageOnCollisionComponent, arg0: float) -> bool


Attributes JSON:
{
  "owner_class": "DamageComponents.DamageOnCollisionComponent", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "shouldDestroy(self: DamageComponents.DamageOnCollisionComponent, arg0: float) -> bool\n", 
    "kind": "native_callable"
  }
}

### DamageComponents.DamageOnCollisionComponent.subscriptionTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DamageComponents.DamageOnCollisionComponent"
}

### DamageComponents.DamageType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  PERCENTS

  ABSOLUTE_VALUE

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ABSOLUTE_VALUE", 
    "PERCENTS", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DamageComponents.DamageType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageType"
}

### DamageComponents.DamageZoneComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "damagePercentRandomization", 
    "damageType", 
    "damageValue", 
    "enterReactionID", 
    "exitReactionID", 
    "period", 
    "zoneType"
  ], 
  "bases": [
    "CGF.IComponent"
  ]
}

### DamageComponents.DamageZoneComponent.damagePercentRandomization

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageZoneComponent"
}

### DamageComponents.DamageZoneComponent.damageType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageZoneComponent"
}

### DamageComponents.DamageZoneComponent.damageValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageZoneComponent"
}

### DamageComponents.DamageZoneComponent.enterReactionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DamageComponents.DamageZoneComponent"
}

### DamageComponents.DamageZoneComponent.exitReactionID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DamageComponents.DamageZoneComponent"
}

### DamageComponents.DamageZoneComponent.period

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageZoneComponent"
}

### DamageComponents.DamageZoneComponent.zoneType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageZoneComponent"
}

### DamageComponents.DamageZoneType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  FIRE_DAMAGE_ZONE

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "FIRE_DAMAGE_ZONE", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DamageComponents.DamageZoneType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.DamageZoneType"
}

### DamageComponents.KillResolveType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Members:

  PUSH

  NONE

  FREEZE

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "FREEZE", 
    "NONE", 
    "PUSH", 
    "name"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### DamageComponents.KillResolveType.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

(self: handle) -> str


Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DamageComponents.KillResolveType"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DamageComponents.DamageOnCollisionComponent — DECLARES_METHOD → DamageComponents.DamageOnCollisionComponent.shouldDestroy (Runtime class dictionary)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.cameraName (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.destroyingTime (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.isDestroying (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.isOnBodyCollision (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.isOnSimulationObjectCollision (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.isOnVehicleCollision (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.killResolveType (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.killSpeed (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — DECLARES_PROPERTY → DamageComponents.DamageOnCollisionComponent.subscriptionTime (Runtime property descriptor)
- DamageComponents.DamageOnCollisionComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- DamageComponents.DamageType — DECLARES_PROPERTY → DamageComponents.DamageType.name (Runtime property descriptor)
- DamageComponents.DamageType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DamageComponents.DamageZoneComponent — DECLARES_PROPERTY → DamageComponents.DamageZoneComponent.damagePercentRandomization (Runtime property descriptor)
- DamageComponents.DamageZoneComponent — DECLARES_PROPERTY → DamageComponents.DamageZoneComponent.damageType (Runtime property descriptor)
- DamageComponents.DamageZoneComponent — DECLARES_PROPERTY → DamageComponents.DamageZoneComponent.damageValue (Runtime property descriptor)
- DamageComponents.DamageZoneComponent — DECLARES_PROPERTY → DamageComponents.DamageZoneComponent.enterReactionID (Runtime property descriptor)
- DamageComponents.DamageZoneComponent — DECLARES_PROPERTY → DamageComponents.DamageZoneComponent.exitReactionID (Runtime property descriptor)
- DamageComponents.DamageZoneComponent — DECLARES_PROPERTY → DamageComponents.DamageZoneComponent.period (Runtime property descriptor)
- DamageComponents.DamageZoneComponent — DECLARES_PROPERTY → DamageComponents.DamageZoneComponent.zoneType (Runtime property descriptor)
- DamageComponents.DamageZoneComponent — INHERITS → CGF.IComponent (Runtime class __bases__)
- DamageComponents.DamageZoneType — DECLARES_PROPERTY → DamageComponents.DamageZoneType.name (Runtime property descriptor)
- DamageComponents.DamageZoneType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DamageComponents.KillResolveType — DECLARES_PROPERTY → DamageComponents.KillResolveType.name (Runtime property descriptor)
- DamageComponents.KillResolveType — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:57Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 25 relationships.
