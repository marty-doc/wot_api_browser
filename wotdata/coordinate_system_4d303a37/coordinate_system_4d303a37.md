# coordinate_system runtime API

- Module: coordinate_system
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:46Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### coordinate_system

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ASSERT_EPS", 
    "AXIS_ALIGNED_DIRECTION", 
    "CoordinateSystem2D", 
    "Vector2", 
    "Vector3", 
    "absolute_import", 
    "getBoundsFromHullPoints", 
    "getSomeOrthogonalVector2"
  ]
}

### coordinate_system.ASSERT_EPS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### coordinate_system.AXIS_ALIGNED_DIRECTION

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "FROM_NAME", 
    "MINUS_X", 
    "MINUS_Z", 
    "OPPOSITE", 
    "PLUS_X", 
    "PLUS_Z", 
    "RANGE", 
    "TO_COORDINATES", 
    "_AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal", 
    "getBoundingBoxSegmentByDirection", 
    "getBoundingBoxSegmentByDirection3D", 
    "toVector"
  ], 
  "bases": []
}

### coordinate_system.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal

- Kind: method
- Signature: (bounds, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "dir"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D

- Kind: method
- Signature: (bounds, dir)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bounds", 
      "dir"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.AXIS_ALIGNED_DIRECTION.toVector

- Kind: method
- Signature: (direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "coordinate_system.AXIS_ALIGNED_DIRECTION", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "direction"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.CoordinateSystem2D

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "invTransform", 
    "transform", 
    "translateByTransformedVector"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### coordinate_system.CoordinateSystem2D.invTransform

- Kind: method
- Signature: (self, transformedPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "coordinate_system.CoordinateSystem2D", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "transformedPoint"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.CoordinateSystem2D.transform

- Kind: method
- Signature: (self, point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "coordinate_system.CoordinateSystem2D", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "point"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.CoordinateSystem2D.translateByTransformedVector

- Kind: method
- Signature: (self, point, transformedVector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "coordinate_system.CoordinateSystem2D", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "point", 
      "transformedVector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.Vector2

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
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

### coordinate_system.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector2"
}

### coordinate_system.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector2"
}

### coordinate_system.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector2"
}

### coordinate_system.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector2"
}

### coordinate_system.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector2"
}

### coordinate_system.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isFinite", 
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

### coordinate_system.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "coordinate_system.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### coordinate_system.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "coordinate_system.Vector3"
}

### coordinate_system.getBoundsFromHullPoints

- Kind: function
- Signature: (hullPoints)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hullPoints"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### coordinate_system.getSomeOrthogonalVector2

- Kind: function
- Signature: (vector)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vector"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/coordinate_system.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- coordinate_system.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → coordinate_system.AXIS_ALIGNED_DIRECTION._AXIS_ALIGNED_DIRECTION__getBoundingBoxSegmentByDirectionInternal (Runtime class dictionary)
- coordinate_system.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection (Runtime class dictionary)
- coordinate_system.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → coordinate_system.AXIS_ALIGNED_DIRECTION.getBoundingBoxSegmentByDirection3D (Runtime class dictionary)
- coordinate_system.AXIS_ALIGNED_DIRECTION — DECLARES_METHOD → coordinate_system.AXIS_ALIGNED_DIRECTION.toVector (Runtime class dictionary)
- coordinate_system.CoordinateSystem2D — DECLARES_METHOD → coordinate_system.CoordinateSystem2D.invTransform (Runtime class dictionary)
- coordinate_system.CoordinateSystem2D — DECLARES_METHOD → coordinate_system.CoordinateSystem2D.transform (Runtime class dictionary)
- coordinate_system.CoordinateSystem2D — DECLARES_METHOD → coordinate_system.CoordinateSystem2D.translateByTransformedVector (Runtime class dictionary)
- coordinate_system.CoordinateSystem2D — INHERITS → __builtin__.object (Runtime class __bases__)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.angle (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.cross2D (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.distSqrTo (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.distTo (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.dot (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.flatDistSqrTo (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.flatDistTo (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.getVector (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.isFinite (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.list (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.normalise (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.scale (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.set (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.setPitchYaw (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.setVector (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.signedAngle (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_METHOD → coordinate_system.Vector2.tuple (Runtime class dictionary)
- coordinate_system.Vector2 — DECLARES_PROPERTY → coordinate_system.Vector2.isReference (Runtime property descriptor)
- coordinate_system.Vector2 — DECLARES_PROPERTY → coordinate_system.Vector2.length (Runtime property descriptor)
- coordinate_system.Vector2 — DECLARES_PROPERTY → coordinate_system.Vector2.lengthSquared (Runtime property descriptor)
- coordinate_system.Vector2 — DECLARES_PROPERTY → coordinate_system.Vector2.x (Runtime property descriptor)
- coordinate_system.Vector2 — DECLARES_PROPERTY → coordinate_system.Vector2.y (Runtime property descriptor)
- coordinate_system.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.angle (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.cross2D (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.distSqrTo (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.distTo (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.dot (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.flatDistSqrTo (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.flatDistTo (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.getVector (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.isFinite (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.isZero (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.list (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.normalise (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.scale (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.set (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.setPitchYaw (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.setVector (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.signedAngle (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_METHOD → coordinate_system.Vector3.tuple (Runtime class dictionary)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.isReference (Runtime property descriptor)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.length (Runtime property descriptor)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.lengthSquared (Runtime property descriptor)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.pitch (Runtime property descriptor)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.x (Runtime property descriptor)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.y (Runtime property descriptor)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.yaw (Runtime property descriptor)
- coordinate_system.Vector3 — DECLARES_PROPERTY → coordinate_system.Vector3.z (Runtime property descriptor)
- coordinate_system.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:59:46Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 58 relationships.
