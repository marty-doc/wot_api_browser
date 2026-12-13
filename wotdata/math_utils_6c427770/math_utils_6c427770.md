# math_utils runtime API

- Module: math_utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:02Z
- Symbols: 123
- Resources: 0

## Runtime symbols

### math_utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "Easing", 
    "FIRFilter", 
    "LowPassFilter", 
    "Math", 
    "MatrixProviders", 
    "RandomVectors", 
    "RangeFilter", 
    "SMAFilter", 
    "T", 
    "Vector2", 
    "Vector3", 
    "VectorConstant", 
    "absolute_import", 
    "almostEqual", 
    "almostZero", 
    "clamp", 
    "clamp01", 
    "clampVector3", 
    "clampVectorLength", 
    "createIdentityMatrix", 
    "createRTMatrix", 
    "createRotationMatrix", 
    "createSRTMatrix", 
    "createTranslationMatrix", 
    "division", 
    "easeInCirc", 
    "easeInCubic", 
    "easeInExpo", 
    "easeInOutCirc", 
    "easeInOutCubic", 
    "easeInOutExpo", 
    "easeInOutQuad", 
    "easeInOutQuart", 
    "easeInOutQuint", 
    "easeInOutSine", 
    "easeInQuad", 
    "easeInQuart", 
    "easeInQuint", 
    "easeInSine", 
    "easeOutCirc", 
    "easeOutCubic", 
    "easeOutExpo", 
    "easeOutQuad", 
    "easeOutQuart", 
    "easeOutQuint", 
    "easeOutSine", 
    "extendBoundingBox", 
    "getCenterFromBox", 
    "lerp", 
    "linearTween", 
    "math", 
    "matrixScale", 
    "random", 
    "reduceTo2PI", 
    "reduceToPI", 
    "setTranslation", 
    "squareIn", 
    "squareInOut", 
    "squareOut", 
    "typing", 
    "xrange"
  ]
}

### math_utils.Easing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "a", 
    "b", 
    "exponentialEasing", 
    "linearEasing", 
    "reset", 
    "squareEasing", 
    "squareEasingInOut", 
    "stopped", 
    "t", 
    "update", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.Easing.a

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.b

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.exponentialEasing

- Kind: method
- Signature: (start, end, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.linearEasing

- Kind: method
- Signature: (a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.reset

- Kind: method
- Signature: (self, a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.squareEasing

- Kind: method
- Signature: (a, b, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.squareEasingInOut

- Kind: method
- Signature: (start, end, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.stopped

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.t

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.Easing"
}

### math_utils.Easing.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Easing"
}

### math_utils.FIRFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.FIRFilter.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.FIRFilter"
}

### math_utils.FIRFilter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.FIRFilter"
}

### math_utils.LowPassFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "add", 
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.LowPassFilter.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.LowPassFilter"
}

### math_utils.LowPassFilter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.LowPassFilter"
}

### math_utils.MatrixProviders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "product"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.MatrixProviders.product

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.MatrixProviders"
}

### math_utils.RandomVectors

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "random2", 
    "random3", 
    "random3Flat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.RandomVectors.random2

- Kind: method
- Signature: (magnitude=1.0, randomGenerator=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.RandomVectors"
}

### math_utils.RandomVectors.random3

- Kind: method
- Signature: (magnitude=1.0, randomGenerator=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.RandomVectors"
}

### math_utils.RandomVectors.random3Flat

- Kind: method
- Signature: (magnitude=1.0, randomGenerator=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.RandomVectors"
}

### math_utils.RangeFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "add", 
    "reset", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.RangeFilter.add

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.RangeFilter"
}

### math_utils.RangeFilter.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "math_utils.RangeFilter"
}

### math_utils.RangeFilter.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.RangeFilter"
}

### math_utils.SMAFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "math_utils.FIRFilter"
  ]
}

### math_utils.Vector2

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

### math_utils.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector2"
}

### math_utils.Vector3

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

### math_utils.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "math_utils.Vector3"
}

### math_utils.VectorConstant

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "Vector2I", 
    "Vector2J", 
    "Vector2One", 
    "Vector2Zero", 
    "Vector3I", 
    "Vector3J", 
    "Vector3K", 
    "Vector3One", 
    "Vector3Zero", 
    "Vector4I", 
    "Vector4J", 
    "Vector4L", 
    "Vector4One", 
    "Vector4Zero"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### math_utils.almostEqual

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.almostZero

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.clamp

- Kind: function
- Signature: (minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.clamp01

- Kind: function
- Signature: (val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.clampVector3

- Kind: function
- Signature: (minVal, maxVal, val)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.clampVectorLength

- Kind: function
- Signature: (minLength, maxLength, vector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.createIdentityMatrix

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.createRTMatrix

- Kind: function
- Signature: (rotation, translation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.createRotationMatrix

- Kind: function
- Signature: (rotation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.createSRTMatrix

- Kind: function
- Signature: (scale, rotation, translation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.createTranslationMatrix

- Kind: function
- Signature: (translation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInCirc

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInCubic

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInExpo

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInOutCirc

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInOutCubic

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInOutExpo

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInOutQuad

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInOutQuart

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInOutQuint

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInOutSine

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInQuad

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInQuart

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInQuint

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeInSine

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeOutCirc

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeOutCubic

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeOutExpo

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeOutQuad

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeOutQuart

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeOutQuint

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.easeOutSine

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.extendBoundingBox

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.getCenterFromBox

- Kind: function
- Signature: (aabb)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.lerp

- Kind: function
- Signature: (a, b, t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.linearTween

- Kind: function
- Signature: (t, c, d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.matrixScale

- Kind: function
- Signature: (vector, scaleCoeff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.reduceTo2PI

- Kind: function
- Signature: (inAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.reduceToPI

- Kind: function
- Signature: (inAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.setTranslation

- Kind: function
- Signature: (matrix, translation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.squareIn

- Kind: function
- Signature: (a, b, t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.squareInOut

- Kind: function
- Signature: (a, b, t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.squareOut

- Kind: function
- Signature: (a, b, t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### math_utils.xrange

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

- math_utils.Easing — DECLARES_METHOD → math_utils.Easing.exponentialEasing (Runtime class dictionary)
- math_utils.Easing — DECLARES_METHOD → math_utils.Easing.linearEasing (Runtime class dictionary)
- math_utils.Easing — DECLARES_METHOD → math_utils.Easing.reset (Runtime class dictionary)
- math_utils.Easing — DECLARES_METHOD → math_utils.Easing.squareEasing (Runtime class dictionary)
- math_utils.Easing — DECLARES_METHOD → math_utils.Easing.squareEasingInOut (Runtime class dictionary)
- math_utils.Easing — DECLARES_METHOD → math_utils.Easing.update (Runtime class dictionary)
- math_utils.Easing — DECLARES_PROPERTY → math_utils.Easing.a (Runtime property descriptor)
- math_utils.Easing — DECLARES_PROPERTY → math_utils.Easing.b (Runtime property descriptor)
- math_utils.Easing — DECLARES_PROPERTY → math_utils.Easing.stopped (Runtime property descriptor)
- math_utils.Easing — DECLARES_PROPERTY → math_utils.Easing.t (Runtime property descriptor)
- math_utils.Easing — DECLARES_PROPERTY → math_utils.Easing.value (Runtime property descriptor)
- math_utils.Easing — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils.FIRFilter — DECLARES_METHOD → math_utils.FIRFilter.add (Runtime class dictionary)
- math_utils.FIRFilter — DECLARES_METHOD → math_utils.FIRFilter.reset (Runtime class dictionary)
- math_utils.FIRFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils.LowPassFilter — DECLARES_METHOD → math_utils.LowPassFilter.add (Runtime class dictionary)
- math_utils.LowPassFilter — DECLARES_METHOD → math_utils.LowPassFilter.reset (Runtime class dictionary)
- math_utils.LowPassFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils.MatrixProviders — DECLARES_METHOD → math_utils.MatrixProviders.product (Runtime class dictionary)
- math_utils.MatrixProviders — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils.RandomVectors — DECLARES_METHOD → math_utils.RandomVectors.random2 (Runtime class dictionary)
- math_utils.RandomVectors — DECLARES_METHOD → math_utils.RandomVectors.random3 (Runtime class dictionary)
- math_utils.RandomVectors — DECLARES_METHOD → math_utils.RandomVectors.random3Flat (Runtime class dictionary)
- math_utils.RandomVectors — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils.RangeFilter — DECLARES_METHOD → math_utils.RangeFilter.add (Runtime class dictionary)
- math_utils.RangeFilter — DECLARES_METHOD → math_utils.RangeFilter.reset (Runtime class dictionary)
- math_utils.RangeFilter — DECLARES_PROPERTY → math_utils.RangeFilter.value (Runtime property descriptor)
- math_utils.RangeFilter — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils.SMAFilter — INHERITS → math_utils.FIRFilter (Runtime class __bases__)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.angle (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.cross2D (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.distSqrTo (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.distTo (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.dot (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.flatDistSqrTo (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.flatDistTo (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.getVector (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.list (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.normalise (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.scale (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.set (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.setPitchYaw (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.setVector (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.signedAngle (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_METHOD → math_utils.Vector2.tuple (Runtime class dictionary)
- math_utils.Vector2 — DECLARES_PROPERTY → math_utils.Vector2.isReference (Runtime property descriptor)
- math_utils.Vector2 — DECLARES_PROPERTY → math_utils.Vector2.length (Runtime property descriptor)
- math_utils.Vector2 — DECLARES_PROPERTY → math_utils.Vector2.lengthSquared (Runtime property descriptor)
- math_utils.Vector2 — DECLARES_PROPERTY → math_utils.Vector2.x (Runtime property descriptor)
- math_utils.Vector2 — DECLARES_PROPERTY → math_utils.Vector2.y (Runtime property descriptor)
- math_utils.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.angle (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.cross2D (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.distSqrTo (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.distTo (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.dot (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.flatDistSqrTo (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.flatDistTo (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.getVector (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.isZero (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.list (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.normalise (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.scale (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.set (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.setPitchYaw (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.setVector (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.signedAngle (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_METHOD → math_utils.Vector3.tuple (Runtime class dictionary)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.isReference (Runtime property descriptor)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.length (Runtime property descriptor)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.lengthSquared (Runtime property descriptor)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.pitch (Runtime property descriptor)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.x (Runtime property descriptor)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.y (Runtime property descriptor)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.yaw (Runtime property descriptor)
- math_utils.Vector3 — DECLARES_PROPERTY → math_utils.Vector3.z (Runtime property descriptor)
- math_utils.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- math_utils.VectorConstant — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils.xrange — INHERITS → __builtin__.object (Runtime class __bases__)
- math_utils — IMPORTS → Math (Runtime module namespace reference)
- math_utils — IMPORTS → math (Runtime module namespace reference)
- math_utils — IMPORTS → random (Runtime module namespace reference)
- math_utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:02Z | runtime_introspection | Read-only REPL inventory: 123 symbols and 83 relationships.
