# grinch.cgf.grinch_sonar_marked_effect_system runtime API

- Module: grinch.cgf.grinch_sonar_marked_effect_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:27Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### grinch.cgf.grinch_sonar_marked_effect_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CGF", 
    "DEFAULT_PREFAB_POSITION", 
    "ExpirableGrinchSonarMarked", 
    "GrinchSonarMarkedEffectSystem", 
    "SONAR_MARKED", 
    "SONAR_PREFAB", 
    "TYPE_CHECKING", 
    "VEHICLE_NAME_PREFAB_POSITION_LOOKUP", 
    "Vector3", 
    "absolute_import", 
    "getDerivedUUID", 
    "getVehicleFromGO"
  ]
}

### grinch.cgf.grinch_sonar_marked_effect_system.ExpirableGrinchSonarMarked

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "category", 
    "domain", 
    "dynComponentName", 
    "editorTitle", 
    "endTime", 
    "hasBeenChanged", 
    "startTime"
  ], 
  "bases": [
    "grinch.cgf.components.ExpirableBase"
  ]
}

### grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "Activated", 
    "Reactions", 
    "Removed", 
    "_onComponentAdded", 
    "_onComponentRemoved", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem._onComponentAdded

- Kind: method
- Signature: (self, expirableGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem"
}

### grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem._onComponentRemoved

- Kind: method
- Signature: (self, componentGO)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem"
}

### grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem"
}

### grinch.cgf.grinch_sonar_marked_effect_system.SONAR_MARKED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.cgf.grinch_sonar_marked_effect_system.SONAR_PREFAB

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.cgf.grinch_sonar_marked_effect_system.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.grinch_sonar_marked_effect_system.Vector3"
}

### grinch.cgf.grinch_sonar_marked_effect_system.getDerivedUUID

- Kind: function
- Signature: (baseUUID, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.cgf.grinch_sonar_marked_effect_system.getVehicleFromGO

- Kind: function
- Signature: (spaceID, gameObject)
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

- grinch.cgf.grinch_sonar_marked_effect_system.ExpirableGrinchSonarMarked — INHERITS → grinch.cgf.components.ExpirableBase (Runtime class __bases__)
- grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem._onComponentAdded (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem._onComponentRemoved (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem.update (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.GrinchSonarMarkedEffectSystem — INHERITS → CGF.System (Runtime class __bases__)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.angle (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.cross2D (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.distSqrTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.distTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.dot (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.flatDistSqrTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.flatDistTo (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.getVector (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.isZero (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.list (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.normalise (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.scale (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.set (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.setPitchYaw (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.setVector (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.signedAngle (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_METHOD → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.tuple (Runtime class dictionary)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.isReference (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.length (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.lengthSquared (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.pitch (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.x (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.y (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.yaw (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — DECLARES_PROPERTY → grinch.cgf.grinch_sonar_marked_effect_system.Vector3.z (Runtime property descriptor)
- grinch.cgf.grinch_sonar_marked_effect_system.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.cgf.grinch_sonar_marked_effect_system — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:52Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 32 relationships.
