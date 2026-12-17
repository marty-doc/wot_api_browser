# grinch.cgf.capturable_point runtime API

- Module: grinch.cgf.capturable_point
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:03:55Z
- Symbols: 76
- Resources: 0

## Runtime symbols

### grinch.cgf.capturable_point

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BigWorld", 
    "CGF", 
    "GrinchCapturablePointComponent", 
    "IS_EDITOR", 
    "Matrix", 
    "Vector3", 
    "Y_MARKER_OFFSET", 
    "absolute_import", 
    "getCapturablePointTransform"
  ]
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_onUpdateRequested", 
    "_sendEvent", 
    "calculateEstTimeLeft", 
    "calculatePercentage", 
    "calculatePointsPerSecond", 
    "capturablePointName", 
    "editorTitle", 
    "maxPoints", 
    "onDestroy", 
    "pointsForInvader", 
    "rollbackPoints", 
    "set_capturablePointOwnerTeam", 
    "set_currentPoints", 
    "set_invadersCount", 
    "set_invadingTeam", 
    "set_isContested", 
    "set_ownershipState", 
    "trigger"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent", 
    "GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr"
  ]
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent._onUpdateRequested

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent._sendEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.calculateEstTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.calculatePercentage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.calculatePointsPerSecond

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_capturablePointOwnerTeam

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_currentPoints

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_invadersCount

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_invadingTeam

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_isContested

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_ownershipState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.GrinchCapturablePointComponent", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "grinch/scripts/client/GrinchCapturablePointComponent.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.cgf.capturable_point.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.cgf.capturable_point.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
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

### grinch.cgf.capturable_point.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Matrix"
}

### grinch.cgf.capturable_point.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Matrix"
}

### grinch.cgf.capturable_point.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Matrix"
}

### grinch.cgf.capturable_point.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Matrix"
}

### grinch.cgf.capturable_point.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Matrix"
}

### grinch.cgf.capturable_point.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.capturable_point.Matrix"
}

### grinch.cgf.capturable_point.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Matrix"
}

### grinch.cgf.capturable_point.Vector3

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

### grinch.cgf.capturable_point.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.cgf.capturable_point.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### grinch.cgf.capturable_point.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.cgf.capturable_point.Vector3"
}

### grinch.cgf.capturable_point.Y_MARKER_OFFSET

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.cgf.capturable_point.getCapturablePointTransform

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/capturable_point.py", 
    "first_line": 17, 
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

- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent._onUpdateRequested (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent._sendEvent (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.calculateEstTimeLeft (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.calculatePercentage (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.calculatePointsPerSecond (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.onDestroy (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_capturablePointOwnerTeam (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_currentPoints (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_invadersCount (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_invadingTeam (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_isContested (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — DECLARES_METHOD → grinch.cgf.capturable_point.GrinchCapturablePointComponent.set_ownershipState (Runtime class dictionary)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — INHERITS → GrinchCapturablePointComponent.GrinchCapturablePointComponentDescr (Runtime class __bases__)
- grinch.cgf.capturable_point.GrinchCapturablePointComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.applyPoint (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.applyToAxis (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.applyToOrigin (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.applyV4Point (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.applyVector (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.get (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.getElement (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.invert (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.invertOrthonormal (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.lookAt (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.orthogonalProjection (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.perspectiveProjection (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.postMultiply (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.preMultiply (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.set (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setElement (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setIdentity (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setRotateX (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setRotateY (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setRotateYPR (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setRotateZ (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setScale (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setTranslate (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_METHOD → grinch.cgf.capturable_point.Matrix.setZero (Runtime class dictionary)
- grinch.cgf.capturable_point.Matrix — DECLARES_PROPERTY → grinch.cgf.capturable_point.Matrix.determinant (Runtime property descriptor)
- grinch.cgf.capturable_point.Matrix — DECLARES_PROPERTY → grinch.cgf.capturable_point.Matrix.isMirrored (Runtime property descriptor)
- grinch.cgf.capturable_point.Matrix — DECLARES_PROPERTY → grinch.cgf.capturable_point.Matrix.pitch (Runtime property descriptor)
- grinch.cgf.capturable_point.Matrix — DECLARES_PROPERTY → grinch.cgf.capturable_point.Matrix.roll (Runtime property descriptor)
- grinch.cgf.capturable_point.Matrix — DECLARES_PROPERTY → grinch.cgf.capturable_point.Matrix.scale (Runtime property descriptor)
- grinch.cgf.capturable_point.Matrix — DECLARES_PROPERTY → grinch.cgf.capturable_point.Matrix.translation (Runtime property descriptor)
- grinch.cgf.capturable_point.Matrix — DECLARES_PROPERTY → grinch.cgf.capturable_point.Matrix.yaw (Runtime property descriptor)
- grinch.cgf.capturable_point.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.angle (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.cross2D (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.distSqrTo (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.distTo (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.dot (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.flatDistSqrTo (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.flatDistTo (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.getVector (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.isFinite (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.isZero (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.list (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.normalise (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.scale (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.set (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.setPitchYaw (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.setVector (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.signedAngle (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_METHOD → grinch.cgf.capturable_point.Vector3.tuple (Runtime class dictionary)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.isReference (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.length (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.lengthSquared (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.pitch (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.x (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.y (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.yaw (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — DECLARES_PROPERTY → grinch.cgf.capturable_point.Vector3.z (Runtime property descriptor)
- grinch.cgf.capturable_point.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.cgf.capturable_point — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.cgf.capturable_point — IMPORTS → CGF (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:03:55Z | runtime_introspection | Read-only REPL inventory: 76 symbols and 75 relationships.
