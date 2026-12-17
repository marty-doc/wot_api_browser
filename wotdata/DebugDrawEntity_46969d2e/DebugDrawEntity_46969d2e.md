# DebugDrawEntity runtime API

- Module: DebugDrawEntity
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:59:59Z
- Symbols: 80
- Resources: 0

## Runtime symbols

### DebugDrawEntity

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 6, 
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
  "owner_class": "DebugDrawEntity.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### DebugDrawEntity.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "seconds", 
      "func"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### DebugDrawEntity.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.CallbackDelayer", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "func"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/helpers/CallbackDelayer.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "position", 
      "text", 
      "color", 
      "textSize"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createBox

- Kind: method
- Signature: (self, position, rotation, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "rotation", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createDirectedLine

- Kind: method
- Signature: (self, pointA, pointB, width)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "pointA", 
      "pointB", 
      "width"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__createSphere

- Kind: method
- Signature: (self, position, radius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "position", 
      "radius"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__getModel

- Kind: method
- Signature: (self, modelName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity._DebugDrawEntity__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity.onEnterWorld

- Kind: method
- Signature: (self, prereqs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prereqs"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.DebugDrawEntity.set_drawObjects

- Kind: method
- Signature: (self, prev)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "DebugDrawEntity.DebugDrawEntity", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prev"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/DebugDrawEntity.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### DebugDrawEntity.Matrix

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

### DebugDrawEntity.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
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

### DebugDrawEntity.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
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
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### DebugDrawEntity.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "DebugDrawEntity.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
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
  "attribute_count": 2, 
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
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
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
  "attribute_count": 0, 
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
- DebugDrawEntity.Vector3 — DECLARES_METHOD → DebugDrawEntity.Vector3.isFinite (Runtime class dictionary)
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

- 2026-12-17T11:59:59Z | runtime_introspection | Read-only REPL inventory: 80 symbols and 81 relationships.
