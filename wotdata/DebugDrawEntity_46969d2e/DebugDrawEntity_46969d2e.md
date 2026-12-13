# DebugDrawEntity runtime API

- Module: DebugDrawEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:40:09Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### DebugDrawEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BigWorld", 
    "CallbackDelayer", 
    "DebugDrawEntity", 
    "GUI", 
    "Matrix", 
    "Vector3", 
    "absolute_import", 
    "defaultdict", 
    "math_utils", 
    "viewvalues", 
    "xrange"
  ]
}

### DebugDrawEntity.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### DebugDrawEntity.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

### DebugDrawEntity.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

### DebugDrawEntity.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

### DebugDrawEntity.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

### DebugDrawEntity.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

### DebugDrawEntity.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer"
}

### DebugDrawEntity.DebugDrawEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BOX_MODEL", 
    "SPHERE_MODEL", 
    "_DebugDrawEntity__create3DText", 
    "_DebugDrawEntity__createBox", 
    "_DebugDrawEntity__createDirectedLine", 
    "_DebugDrawEntity__createSphere", 
    "_DebugDrawEntity__getModel", 
    "_DebugDrawEntity__update", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "set_drawObjects"
  ], 
  "bases": [
    "BigWorld.Entity"
  ]
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__create3DText

- Kind: method
- Signature: (self, position, text, color, textSize)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createBox

- Kind: method
- Signature: (self, position, rotation, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createDirectedLine

- Kind: method
- Signature: (self, pointA, pointB, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createSphere

- Kind: method
- Signature: (self, position, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__getModel

- Kind: method
- Signature: (self, modelName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.DebugDrawEntity.set_drawObjects

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity"
}

### DebugDrawEntity.Matrix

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

### DebugDrawEntity.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Matrix"
}

### DebugDrawEntity.Vector3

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

### DebugDrawEntity.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "DebugDrawEntity.Vector3"
}

### DebugDrawEntity.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### DebugDrawEntity.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### DebugDrawEntity.xrange

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

xrange(stop) -> xrange object
xrange(start, stop[, step]) -> xrange object

Like range(), but instead of returning a list, returns an object that
generates the numbers in the range on demand.  For looping, this is 
slightly faster than range() and more memory efficient.

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- DebugDrawEntity.CallbackDelayer — DECLARES_METHOD → DebugDrawEntity.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer — DECLARES_METHOD → DebugDrawEntity.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer — DECLARES_METHOD → DebugDrawEntity.CallbackDelayer.delayCallback (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer — DECLARES_METHOD → DebugDrawEntity.CallbackDelayer.destroy (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer — DECLARES_METHOD → DebugDrawEntity.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer — DECLARES_METHOD → DebugDrawEntity.CallbackDelayer.stopCallback (Runtime class dictionary)
- DebugDrawEntity.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__create3DText (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createBox (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createDirectedLine (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createSphere (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__getModel (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__update (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity.onEnterWorld (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity.onLeaveWorld (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — DECLARES_METHOD → DebugDrawEntity.DebugDrawEntity.set_drawObjects (Runtime class dictionary)
- DebugDrawEntity.DebugDrawEntity — INHERITS → BigWorld.Entity (Runtime class __bases__)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.applyPoint (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.applyToAxis (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.applyToOrigin (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.applyV4Point (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.applyVector (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.get (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.getElement (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.invert (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.invertOrthonormal (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.lookAt (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.orthogonalProjection (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.perspectiveProjection (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.postMultiply (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.preMultiply (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.set (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setElement (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setIdentity (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setRotateX (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setRotateY (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setRotateYPR (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setRotateZ (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setScale (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setTranslate (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_METHOD → DebugDrawEntity.Matrix.setZero (Runtime class dictionary)
- DebugDrawEntity.Matrix — DECLARES_PROPERTY → DebugDrawEntity.Matrix.determinant (Runtime property descriptor)
- DebugDrawEntity.Matrix — DECLARES_PROPERTY → DebugDrawEntity.Matrix.isMirrored (Runtime property descriptor)
- DebugDrawEntity.Matrix — DECLARES_PROPERTY → DebugDrawEntity.Matrix.pitch (Runtime property descriptor)
- DebugDrawEntity.Matrix — DECLARES_PROPERTY → DebugDrawEntity.Matrix.roll (Runtime property descriptor)
- DebugDrawEntity.Matrix — DECLARES_PROPERTY → DebugDrawEntity.Matrix.scale (Runtime property descriptor)
- DebugDrawEntity.Matrix — DECLARES_PROPERTY → DebugDrawEntity.Matrix.translation (Runtime property descriptor)
- DebugDrawEntity.Matrix — DECLARES_PROPERTY → DebugDrawEntity.Matrix.yaw (Runtime property descriptor)
- DebugDrawEntity.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.angle (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.cross2D (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.distSqrTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.distTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.dot (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.flatDistSqrTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.flatDistTo (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.getVector (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.isZero (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.list (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.normalise (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.scale (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.set (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.setPitchYaw (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.setVector (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.signedAngle (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.tuple (Runtime class dictionary)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.isReference (Runtime property descriptor)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.length (Runtime property descriptor)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.lengthSquared (Runtime property descriptor)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.pitch (Runtime property descriptor)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.x (Runtime property descriptor)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.y (Runtime property descriptor)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.yaw (Runtime property descriptor)
- DebugDrawEntity.Vector3 — DECLARES_PROPERTY → DebugDrawEntity.Vector3.z (Runtime property descriptor)
- DebugDrawEntity.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- DebugDrawEntity.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- DebugDrawEntity.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- DebugDrawEntity — IMPORTS → BigWorld (Runtime module namespace reference)
- DebugDrawEntity — IMPORTS → GUI (Runtime module namespace reference)
- DebugDrawEntity — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:40:09Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 80 relationships.
