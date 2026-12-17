# dict2model.extensions.color runtime API

- Module: dict2model.extensions.color
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:04Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### dict2model.extensions.color

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "ColorModel", 
    "Float", 
    "HexColorCode", 
    "Schema", 
    "Vector4", 
    "absolute_import", 
    "colorSchema", 
    "models", 
    "validate"
  ]
}

### dict2model.extensions.color.ColorModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_ColorModel__blue", 
    "_ColorModel__green", 
    "_ColorModel__red", 
    "_reprArgs", 
    "alpha", 
    "blue", 
    "code", 
    "green", 
    "red", 
    "toFloats"
  ], 
  "bases": [
    "dict2model.models.Model"
  ]
}

### dict2model.extensions.color.ColorModel._reprArgs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.ColorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/extensions/color.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.extensions.color.ColorModel.blue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.ColorModel"
}

### dict2model.extensions.color.ColorModel.green

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.ColorModel"
}

### dict2model.extensions.color.ColorModel.red

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.ColorModel"
}

### dict2model.extensions.color.ColorModel.toFloats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.ColorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/dict2model/extensions/color.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### dict2model.extensions.color.Float

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "numberType"
  ], 
  "bases": [
    "dict2model.fields.Number"
  ]
}

### dict2model.extensions.color.HexColorCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "COLOR_CODE_RE"
  ], 
  "bases": [
    "dict2model.fields.String"
  ]
}

### dict2model.extensions.color.Schema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_checkUnknown", 
    "_deserialize", 
    "_deserializedValidators", 
    "_fields", 
    "_modelClass", 
    "_serialize", 
    "_serializedValidators", 
    "deserialize", 
    "serialize"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### dict2model.extensions.color.Schema._deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 192, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.color.Schema._serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Schema", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.color.Schema.deserialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.color.Schema.serialize

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Schema", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "incoming", 
      "filter_", 
      "silent", 
      "logError", 
      "skipValidation"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "False", 
      "True", 
      "False"
    ], 
    "filename": "scripts/common/dict2model/schemas.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### dict2model.extensions.color.Vector4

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

### dict2model.extensions.color.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector4) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector4) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector4) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

### dict2model.extensions.color.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

### dict2model.extensions.color.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

### dict2model.extensions.color.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector4) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector4, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector4, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector4, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "dict2model.extensions.color.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector4) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### dict2model.extensions.color.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

### dict2model.extensions.color.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

### dict2model.extensions.color.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

### dict2model.extensions.color.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "dict2model.extensions.color.Vector4"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- dict2model.extensions.color.ColorModel — DECLARES_METHOD → dict2model.extensions.color.ColorModel._reprArgs (Runtime class dictionary)
- dict2model.extensions.color.ColorModel — DECLARES_METHOD → dict2model.extensions.color.ColorModel.toFloats (Runtime class dictionary)
- dict2model.extensions.color.ColorModel — DECLARES_PROPERTY → dict2model.extensions.color.ColorModel.blue (Runtime property descriptor)
- dict2model.extensions.color.ColorModel — DECLARES_PROPERTY → dict2model.extensions.color.ColorModel.green (Runtime property descriptor)
- dict2model.extensions.color.ColorModel — DECLARES_PROPERTY → dict2model.extensions.color.ColorModel.red (Runtime property descriptor)
- dict2model.extensions.color.ColorModel — INHERITS → dict2model.models.Model (Runtime class __bases__)
- dict2model.extensions.color.Float — INHERITS → dict2model.fields.Number (Runtime class __bases__)
- dict2model.extensions.color.HexColorCode — INHERITS → dict2model.fields.String (Runtime class __bases__)
- dict2model.extensions.color.Schema — DECLARES_METHOD → dict2model.extensions.color.Schema._deserialize (Runtime class dictionary)
- dict2model.extensions.color.Schema — DECLARES_METHOD → dict2model.extensions.color.Schema._serialize (Runtime class dictionary)
- dict2model.extensions.color.Schema — DECLARES_METHOD → dict2model.extensions.color.Schema.deserialize (Runtime class dictionary)
- dict2model.extensions.color.Schema — DECLARES_METHOD → dict2model.extensions.color.Schema.serialize (Runtime class dictionary)
- dict2model.extensions.color.Schema — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.cross2D (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.distSqrTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.distTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.dot (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.flatDistSqrTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.flatDistTo (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.getVector (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.isFinite (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.list (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.normalise (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.scale (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.set (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.setPitchYaw (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.setVector (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_METHOD → dict2model.extensions.color.Vector4.tuple (Runtime class dictionary)
- dict2model.extensions.color.Vector4 — DECLARES_PROPERTY → dict2model.extensions.color.Vector4.isReference (Runtime property descriptor)
- dict2model.extensions.color.Vector4 — DECLARES_PROPERTY → dict2model.extensions.color.Vector4.length (Runtime property descriptor)
- dict2model.extensions.color.Vector4 — DECLARES_PROPERTY → dict2model.extensions.color.Vector4.lengthSquared (Runtime property descriptor)
- dict2model.extensions.color.Vector4 — DECLARES_PROPERTY → dict2model.extensions.color.Vector4.w (Runtime property descriptor)
- dict2model.extensions.color.Vector4 — DECLARES_PROPERTY → dict2model.extensions.color.Vector4.x (Runtime property descriptor)
- dict2model.extensions.color.Vector4 — DECLARES_PROPERTY → dict2model.extensions.color.Vector4.y (Runtime property descriptor)
- dict2model.extensions.color.Vector4 — DECLARES_PROPERTY → dict2model.extensions.color.Vector4.z (Runtime property descriptor)
- dict2model.extensions.color.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- dict2model.extensions.color — IMPORTS → dict2model.models (Runtime module namespace reference)
- dict2model.extensions.color — IMPORTS → dict2model.validate (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:04Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 38 relationships.
