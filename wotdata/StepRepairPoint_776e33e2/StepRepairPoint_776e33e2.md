# StepRepairPoint runtime API

- Module: StepRepairPoint
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:22Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### StepRepairPoint

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "ENVIRONMENT_EFFECTS_CONFIG_FILE", 
    "Matrix", 
    "ResMgr", 
    "SoundGroups", 
    "StepRepairPoint", 
    "Vector2", 
    "_StepRepairPointSettingsCache", 
    "_g_stepRepairPointSettings", 
    "absolute_import"
  ]
}

### StepRepairPoint.ENVIRONMENT_EFFECTS_CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### StepRepairPoint.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### StepRepairPoint.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Matrix"
}

### StepRepairPoint.StepRepairPoint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_COLOR", 
    "_OVER_TERRAIN_HEIGHT", 
    "isActiveForPlayerTeam", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "prerequisites", 
    "set_team"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### StepRepairPoint.StepRepairPoint.isActiveForPlayerTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StepRepairPoint.StepRepairPoint"
}

### StepRepairPoint.StepRepairPoint.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StepRepairPoint.StepRepairPoint"
}

### StepRepairPoint.StepRepairPoint.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StepRepairPoint.StepRepairPoint"
}

### StepRepairPoint.StepRepairPoint.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StepRepairPoint.StepRepairPoint"
}

### StepRepairPoint.StepRepairPoint.set_team

- Kind: method
- Signature: (self, oldValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StepRepairPoint.StepRepairPoint"
}

### StepRepairPoint.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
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
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### StepRepairPoint.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "StepRepairPoint.Vector2"
}

### StepRepairPoint._StepRepairPointSettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "initSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### StepRepairPoint._StepRepairPointSettingsCache.initSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "StepRepairPoint._StepRepairPointSettingsCache"
}

### StepRepairPoint._g_stepRepairPointSettings

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.NoneType"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.applyPoint (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.applyToAxis (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.applyToOrigin (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.applyV4Point (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.applyVector (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.get (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.getElement (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.invert (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.invertOrthonormal (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.lookAt (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.orthogonalProjection (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.perspectiveProjection (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.postMultiply (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.preMultiply (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.set (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setElement (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setIdentity (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setRotateX (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setRotateY (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setRotateYPR (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setRotateZ (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setScale (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setTranslate (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_METHOD → StepRepairPoint.Matrix.setZero (Runtime class dictionary)
- StepRepairPoint.Matrix — DECLARES_PROPERTY → StepRepairPoint.Matrix.determinant (Runtime property descriptor)
- StepRepairPoint.Matrix — DECLARES_PROPERTY → StepRepairPoint.Matrix.isMirrored (Runtime property descriptor)
- StepRepairPoint.Matrix — DECLARES_PROPERTY → StepRepairPoint.Matrix.pitch (Runtime property descriptor)
- StepRepairPoint.Matrix — DECLARES_PROPERTY → StepRepairPoint.Matrix.roll (Runtime property descriptor)
- StepRepairPoint.Matrix — DECLARES_PROPERTY → StepRepairPoint.Matrix.scale (Runtime property descriptor)
- StepRepairPoint.Matrix — DECLARES_PROPERTY → StepRepairPoint.Matrix.translation (Runtime property descriptor)
- StepRepairPoint.Matrix — DECLARES_PROPERTY → StepRepairPoint.Matrix.yaw (Runtime property descriptor)
- StepRepairPoint.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- StepRepairPoint.StepRepairPoint — DECLARES_METHOD → StepRepairPoint.StepRepairPoint.isActiveForPlayerTeam (Runtime class dictionary)
- StepRepairPoint.StepRepairPoint — DECLARES_METHOD → StepRepairPoint.StepRepairPoint.onEnterWorld (Runtime class dictionary)
- StepRepairPoint.StepRepairPoint — DECLARES_METHOD → StepRepairPoint.StepRepairPoint.onLeaveWorld (Runtime class dictionary)
- StepRepairPoint.StepRepairPoint — DECLARES_METHOD → StepRepairPoint.StepRepairPoint.prerequisites (Runtime class dictionary)
- StepRepairPoint.StepRepairPoint — DECLARES_METHOD → StepRepairPoint.StepRepairPoint.set_team (Runtime class dictionary)
- StepRepairPoint.StepRepairPoint — INHERITS → BigWorld.Entity (Runtime class __bases__)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.angle (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.cross2D (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.distSqrTo (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.distTo (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.dot (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.flatDistSqrTo (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.flatDistTo (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.getVector (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.list (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.normalise (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.scale (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.set (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.setPitchYaw (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.setVector (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.signedAngle (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_METHOD → StepRepairPoint.Vector2.tuple (Runtime class dictionary)
- StepRepairPoint.Vector2 — DECLARES_PROPERTY → StepRepairPoint.Vector2.isReference (Runtime property descriptor)
- StepRepairPoint.Vector2 — DECLARES_PROPERTY → StepRepairPoint.Vector2.length (Runtime property descriptor)
- StepRepairPoint.Vector2 — DECLARES_PROPERTY → StepRepairPoint.Vector2.lengthSquared (Runtime property descriptor)
- StepRepairPoint.Vector2 — DECLARES_PROPERTY → StepRepairPoint.Vector2.x (Runtime property descriptor)
- StepRepairPoint.Vector2 — DECLARES_PROPERTY → StepRepairPoint.Vector2.y (Runtime property descriptor)
- StepRepairPoint.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- StepRepairPoint._StepRepairPointSettingsCache — DECLARES_METHOD → StepRepairPoint._StepRepairPointSettingsCache.initSettings (Runtime class dictionary)
- StepRepairPoint._StepRepairPointSettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- StepRepairPoint — IMPORTS → AnimationSequence (Runtime module namespace reference)
- StepRepairPoint — IMPORTS → BigWorld (Runtime module namespace reference)
- StepRepairPoint — IMPORTS → ResMgr (Runtime module namespace reference)
- StepRepairPoint — IMPORTS → SoundGroups (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:22Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 66 relationships.
