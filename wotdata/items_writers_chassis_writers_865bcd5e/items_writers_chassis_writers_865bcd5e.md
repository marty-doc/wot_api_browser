# items.writers.chassis_writers runtime API

- Module: items.writers.chassis_writers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:58:49Z
- Symbols: 37
- Resources: 0

## Runtime symbols

### items.writers.chassis_writers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "ResMgr", 
    "Vector3", 
    "_xml", 
    "absolute_import", 
    "shared_writers", 
    "viewitems", 
    "writeGroundNodes", 
    "writeMudEffect", 
    "writeSplineDesc", 
    "writeTraces", 
    "writeTrackBasicParams", 
    "writeTrackNodes", 
    "writeTrackSplineParams", 
    "writeWheelsAndGroups"
  ]
}

### items.writers.chassis_writers.Vector3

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

### items.writers.chassis_writers.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "items.writers.chassis_writers.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### items.writers.chassis_writers.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "items.writers.chassis_writers.Vector3"
}

### items.writers.chassis_writers.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### items.writers.chassis_writers.writeGroundNodes

- Kind: function
- Signature: (groups, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groups", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.chassis_writers.writeMudEffect

- Kind: function
- Signature: (effect, cache, section, subsectionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "effect", 
      "cache", 
      "section", 
      "subsectionName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.chassis_writers.writeSplineDesc

- Kind: function
- Signature: (splineDesc, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "splineDesc", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.chassis_writers.writeTraces

- Kind: function
- Signature: (traces, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "traces", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.chassis_writers.writeTrackBasicParams

- Kind: function
- Signature: (trackBasicParams, section, cache)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "trackBasicParams", 
      "section", 
      "cache"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.chassis_writers.writeTrackNodes

- Kind: function
- Signature: (nodes, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "nodes", 
      "section"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.chassis_writers.writeTrackSplineParams

- Kind: function
- Signature: (trackSplineParams, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "trackSplineParams", 
      "section"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### items.writers.chassis_writers.writeWheelsAndGroups

- Kind: function
- Signature: (wheelsConfig, section, materialData, chassisName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "wheelsConfig", 
      "section", 
      "materialData", 
      "chassisName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/writers/chassis_writers.py", 
    "first_line": 12, 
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

- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.angle (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.cross2D (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.distSqrTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.distTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.dot (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.flatDistSqrTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.flatDistTo (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.getVector (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.isFinite (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.isZero (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.list (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.normalise (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.scale (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.set (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.setPitchYaw (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.setVector (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.signedAngle (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_METHOD → items.writers.chassis_writers.Vector3.tuple (Runtime class dictionary)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.isReference (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.length (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.lengthSquared (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.pitch (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.x (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.y (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.yaw (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — DECLARES_PROPERTY → items.writers.chassis_writers.Vector3.z (Runtime property descriptor)
- items.writers.chassis_writers.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- items.writers.chassis_writers — IMPORTS → ResMgr (Runtime module namespace reference)
- items.writers.chassis_writers — IMPORTS → items._xml (Runtime module namespace reference)
- items.writers.chassis_writers — IMPORTS → items.writers.shared_writers (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:58:49Z | runtime_introspection | Read-only REPL inventory: 37 symbols and 30 relationships.
