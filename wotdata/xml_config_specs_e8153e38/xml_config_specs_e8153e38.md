# xml_config_specs runtime API

- Module: xml_config_specs
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:16:00Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### xml_config_specs

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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
  "attribute_count": 2, 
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
  "attribute_count": 2, 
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
  "owner_class": "xml_config_specs.DictParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml_config_specs.EnumParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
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
  "owner_class": "xml_config_specs.EnumParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml_config_specs.FloatParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 1, 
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
  "owner_class": "xml_config_specs.IParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml_config_specs.IntParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "attribute_count": 1, 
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
  "owner_class": "xml_config_specs.JsonParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml_config_specs.ListParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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
  "owner_class": "xml_config_specs.ListParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml_config_specs.ObjParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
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
  "owner_class": "xml_config_specs.ObjParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml_config_specs.SimpleParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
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
  "owner_class": "xml_config_specs.SimpleParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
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
  "owner_class": "xml_config_specs.SimpleParam", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/xml_config_specs.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### xml_config_specs.StrParam

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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

### xml_config_specs.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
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
  "attribute_count": 2, 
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

### xml_config_specs.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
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
  "attribute_count": 2, 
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
  "attribute_count": 22, 
  "attribute_names": [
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
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector4) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector4) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector4) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector4) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector4, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector4, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector4, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### xml_config_specs.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "xml_config_specs.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector4) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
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
  "attribute_count": 2, 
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
- xml_config_specs.Vector2 — DECLARES_METHOD → xml_config_specs.Vector2.isFinite (Runtime class dictionary)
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
- xml_config_specs.Vector3 — DECLARES_METHOD → xml_config_specs.Vector3.isFinite (Runtime class dictionary)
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
- xml_config_specs.Vector4 — DECLARES_METHOD → xml_config_specs.Vector4.isFinite (Runtime class dictionary)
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

- 2026-12-17T13:16:00Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 98 relationships.
