# gui.hangar_config runtime API

- Module: gui.hangar_config
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:47:14Z
- Symbols: 34
- Resources: 0

## Runtime symbols

### gui.hangar_config

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "HangarConfig", 
    "Vector3", 
    "absolute_import", 
    "component_constants", 
    "math"
  ]
}

### gui.hangar_config.HangarConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "camCapsuleGunScale", 
    "camCapsuleScale", 
    "camMinDistVehicleHullLengthK", 
    "cameraName", 
    "cfg", 
    "emblemsAlphaDamaged", 
    "emblemsAlphaUndamaged", 
    "get", 
    "loadConfig", 
    "loadConfigValue", 
    "loadCustomizationConfig", 
    "loadDefaultHangarConfig", 
    "loadSecondaryConfig", 
    "pivotTransform", 
    "shadowDefaultTextureName", 
    "shadowDeferredYOffset", 
    "shadowEmptyTextureName", 
    "shadowForwardYOffset", 
    "shadowLightDir", 
    "shadowModelName", 
    "translation", 
    "vStartAngles", 
    "vStartPos", 
    "vehicleGunPitch", 
    "vehicleTurretYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.hangar_config.HangarConfig.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_config.HangarConfig"
}

### gui.hangar_config.HangarConfig.loadConfig

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_config.HangarConfig"
}

### gui.hangar_config.HangarConfig.loadConfigValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_config.HangarConfig"
}

### gui.hangar_config.HangarConfig.loadCustomizationConfig

- Kind: method
- Signature: (self, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_config.HangarConfig"
}

### gui.hangar_config.HangarConfig.loadDefaultHangarConfig

- Kind: method
- Signature: (self, xml, hangarPathKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_config.HangarConfig"
}

### gui.hangar_config.HangarConfig.loadSecondaryConfig

- Kind: method
- Signature: (self, xml)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.hangar_config.HangarConfig"
}

### gui.hangar_config.Vector3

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

### gui.hangar_config.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.hangar_config.Vector3"
}

### gui.hangar_config.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.hangar_config.Vector3"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.hangar_config.HangarConfig — DECLARES_METHOD → gui.hangar_config.HangarConfig.get (Runtime class dictionary)
- gui.hangar_config.HangarConfig — DECLARES_METHOD → gui.hangar_config.HangarConfig.loadConfig (Runtime class dictionary)
- gui.hangar_config.HangarConfig — DECLARES_METHOD → gui.hangar_config.HangarConfig.loadConfigValue (Runtime class dictionary)
- gui.hangar_config.HangarConfig — DECLARES_METHOD → gui.hangar_config.HangarConfig.loadCustomizationConfig (Runtime class dictionary)
- gui.hangar_config.HangarConfig — DECLARES_METHOD → gui.hangar_config.HangarConfig.loadDefaultHangarConfig (Runtime class dictionary)
- gui.hangar_config.HangarConfig — DECLARES_METHOD → gui.hangar_config.HangarConfig.loadSecondaryConfig (Runtime class dictionary)
- gui.hangar_config.HangarConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.angle (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.cross2D (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.distSqrTo (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.distTo (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.dot (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.flatDistSqrTo (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.flatDistTo (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.getVector (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.isZero (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.list (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.normalise (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.scale (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.set (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.setPitchYaw (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.setVector (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.signedAngle (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_METHOD → gui.hangar_config.Vector3.tuple (Runtime class dictionary)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.isReference (Runtime property descriptor)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.length (Runtime property descriptor)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.lengthSquared (Runtime property descriptor)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.pitch (Runtime property descriptor)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.x (Runtime property descriptor)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.y (Runtime property descriptor)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.yaw (Runtime property descriptor)
- gui.hangar_config.Vector3 — DECLARES_PROPERTY → gui.hangar_config.Vector3.z (Runtime property descriptor)
- gui.hangar_config.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- gui.hangar_config — IMPORTS → items.components.component_constants (Runtime module namespace reference)
- gui.hangar_config — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:14Z | runtime_introspection | Read-only REPL inventory: 34 symbols and 35 relationships.
