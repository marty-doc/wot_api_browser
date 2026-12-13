# xml_config_specs runtime API

- Module: xml_config_specs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:31Z
- Symbols: 96
- Resources: 0

## Runtime symbols

### xml_config_specs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BoolParam", 
    "DictParam", 
    "EnumParam", 
    "FloatParam", 
    "IParam", 
    "IntParam", 
    "JsonParam", 
    "ListParam", 
    "ObjParam", 
    "SimpleParam", 
    "StrParam", 
    "TYPE_CHECKING", 
    "Vector2", 
    "Vector2Param", 
    "Vector3", 
    "Vector3Param", 
    "Vector4", 
    "Vector4Param", 
    "absolute_import", 
    "json"
  ]
}

### xml_config_specs.BoolParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.DictParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.DictParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.DictParam"
}

### xml_config_specs.EnumParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_read"
  ], 
  "bases": [
    "xml_config_specs.StrParam"
  ]
}

### xml_config_specs.EnumParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.EnumParam"
}

### xml_config_specs.FloatParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.IParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "read"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### xml_config_specs.IParam.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.IParam"
}

### xml_config_specs.IntParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.JsonParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.JsonParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.JsonParam"
}

### xml_config_specs.ListParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.ListParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.ListParam"
}

### xml_config_specs.ObjParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "Obj", 
    "_DEFAULT", 
    "_read"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.ObjParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.ObjParam"
}

### xml_config_specs.SimpleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD", 
    "_read", 
    "default", 
    "name", 
    "read"
  ], 
  "bases": [
    "xml_config_specs.IParam"
  ]
}

### xml_config_specs.SimpleParam._read

- Kind: method
- Signature: (self, section, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.SimpleParam"
}

### xml_config_specs.SimpleParam.default

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.SimpleParam"
}

### xml_config_specs.SimpleParam.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.SimpleParam"
}

### xml_config_specs.SimpleParam.read

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "xml_config_specs.SimpleParam"
}

### xml_config_specs.StrParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### xml_config_specs.Vector2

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

### xml_config_specs.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector2"
}

### xml_config_specs.Vector2Param

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.Vector3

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

### xml_config_specs.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector3"
}

### xml_config_specs.Vector3Param

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

### xml_config_specs.Vector4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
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
    "tuple", 
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### xml_config_specs.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "xml_config_specs.Vector4"
}

### xml_config_specs.Vector4Param

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_DEFAULT", 
    "_SIMPLE_METHOD"
  ], 
  "bases": [
    "xml_config_specs.SimpleParam"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- xml_config_specs.BoolParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.DictParam — DECLARES_METHOD → xml_config_specs.DictParam._read (Runtime class dictionary)
- xml_config_specs.DictParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.EnumParam — DECLARES_METHOD → xml_config_specs.EnumParam._read (Runtime class dictionary)
- xml_config_specs.EnumParam — INHERITS → xml_config_specs.StrParam (Runtime class __bases__)
- xml_config_specs.FloatParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.IParam — DECLARES_METHOD → xml_config_specs.IParam.read (Runtime class dictionary)
- xml_config_specs.IParam — INHERITS → __builtin__.object (Runtime class __bases__)
- xml_config_specs.IntParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.JsonParam — DECLARES_METHOD → xml_config_specs.JsonParam._read (Runtime class dictionary)
- xml_config_specs.JsonParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.ListParam — DECLARES_METHOD → xml_config_specs.ListParam._read (Runtime class dictionary)
- xml_config_specs.ListParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.ObjParam — DECLARES_METHOD → xml_config_specs.ObjParam._read (Runtime class dictionary)
- xml_config_specs.ObjParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.SimpleParam — DECLARES_METHOD → xml_config_specs.SimpleParam._read (Runtime class dictionary)
- xml_config_specs.SimpleParam — DECLARES_METHOD → xml_config_specs.SimpleParam.read (Runtime class dictionary)
- xml_config_specs.SimpleParam — DECLARES_PROPERTY → xml_config_specs.SimpleParam.default (Runtime property descriptor)
- xml_config_specs.SimpleParam — DECLARES_PROPERTY → xml_config_specs.SimpleParam.name (Runtime property descriptor)
- xml_config_specs.SimpleParam — INHERITS → xml_config_specs.IParam (Runtime class __bases__)
- xml_config_specs.StrParam — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.Vector2Param — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.angle (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.cross2D (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.distSqrTo (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.distTo (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.dot (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.flatDistSqrTo (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.flatDistTo (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.getVector (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.list (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.normalise (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.scale (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.set (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.setPitchYaw (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.setVector (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.signedAngle (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.tuple (Runtime class dictionary)
- xml_config_specs.Vector2 — DECLARES_PROPERTY → xml_config_specs.Vector2.isReference (Runtime property descriptor)
- xml_config_specs.Vector2 — DECLARES_PROPERTY → xml_config_specs.Vector2.length (Runtime property descriptor)
- xml_config_specs.Vector2 — DECLARES_PROPERTY → xml_config_specs.Vector2.lengthSquared (Runtime property descriptor)
- xml_config_specs.Vector2 — DECLARES_PROPERTY → xml_config_specs.Vector2.x (Runtime property descriptor)
- xml_config_specs.Vector2 — DECLARES_PROPERTY → xml_config_specs.Vector2.y (Runtime property descriptor)
- xml_config_specs.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- xml_config_specs.Vector3Param — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.angle (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.cross2D (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.distSqrTo (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.distTo (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.dot (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.flatDistSqrTo (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.flatDistTo (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.getVector (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.isZero (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.list (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.normalise (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.scale (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.set (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.setPitchYaw (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.setVector (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.signedAngle (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.tuple (Runtime class dictionary)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.isReference (Runtime property descriptor)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.length (Runtime property descriptor)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.lengthSquared (Runtime property descriptor)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.pitch (Runtime property descriptor)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.x (Runtime property descriptor)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.y (Runtime property descriptor)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.yaw (Runtime property descriptor)
- xml_config_specs.Vector3 — DECLARES_PROPERTY → xml_config_specs.Vector3.z (Runtime property descriptor)
- xml_config_specs.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- xml_config_specs.Vector4Param — INHERITS → xml_config_specs.SimpleParam (Runtime class __bases__)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.cross2D (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.distSqrTo (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.distTo (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.dot (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.flatDistSqrTo (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.flatDistTo (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.getVector (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.list (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.normalise (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.scale (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.set (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.setPitchYaw (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.setVector (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.tuple (Runtime class dictionary)
- xml_config_specs.Vector4 — DECLARES_PROPERTY → xml_config_specs.Vector4.isReference (Runtime property descriptor)
- xml_config_specs.Vector4 — DECLARES_PROPERTY → xml_config_specs.Vector4.length (Runtime property descriptor)
- xml_config_specs.Vector4 — DECLARES_PROPERTY → xml_config_specs.Vector4.lengthSquared (Runtime property descriptor)
- xml_config_specs.Vector4 — DECLARES_PROPERTY → xml_config_specs.Vector4.w (Runtime property descriptor)
- xml_config_specs.Vector4 — DECLARES_PROPERTY → xml_config_specs.Vector4.x (Runtime property descriptor)
- xml_config_specs.Vector4 — DECLARES_PROPERTY → xml_config_specs.Vector4.y (Runtime property descriptor)
- xml_config_specs.Vector4 — DECLARES_PROPERTY → xml_config_specs.Vector4.z (Runtime property descriptor)
- xml_config_specs.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- xml_config_specs — IMPORTS → json (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:31Z | runtime_introspection | Read-only REPL inventory: 96 symbols and 95 relationships.
