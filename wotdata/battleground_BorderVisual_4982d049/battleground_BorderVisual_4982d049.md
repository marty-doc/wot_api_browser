# battleground.BorderVisual runtime API

- Module: battleground.BorderVisual
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:50:37Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### battleground.BorderVisual

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "BORDER_VISUAL_TAG", 
    "BigWorld", 
    "BorderVisual", 
    "CONFIG_FILE", 
    "DashesParams", 
    "Matrix", 
    "ModelSetting", 
    "ResMgr", 
    "SECTOR_EDGE_STATE", 
    "Vector3", 
    "VisualSetting", 
    "_readModelSetting", 
    "_readVisualSettings", 
    "_xml", 
    "absolute_import", 
    "division", 
    "g_borderVisualSettings", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "viewitems"
  ]
}

### battleground.BorderVisual.BORDER_VISUAL_TAG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battleground.BorderVisual.BorderVisual

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_BorderVisual__DEFAULT_DASH_COLOR", 
    "_BorderVisual__DEFAULT_DASH_SIZE", 
    "_BorderVisual__getDashesParams", 
    "create", 
    "destroy", 
    "showState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battleground.BorderVisual.BorderVisual._BorderVisual__getDashesParams

- Kind: method
- Signature: (self, edgeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.BorderVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "edgeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.BorderVisual.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.BorderVisual", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "fromPos", 
      "toPos", 
      "currentEdgeState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.BorderVisual.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.BorderVisual", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.BorderVisual.showState

- Kind: method
- Signature: (self, edgeState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.BorderVisual", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "edgeState"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.CONFIG_FILE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### battleground.BorderVisual.DashesParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DashesParams(size, color, shift, offset)

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "color", 
    "offset", 
    "shift", 
    "size"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.BorderVisual.DashesParams._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.DashesParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.DashesParams._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DashesParams object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.DashesParams", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.DashesParams._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DashesParams object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.DashesParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battleground.BorderVisual.DashesParams.color

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

### battleground.BorderVisual.DashesParams.offset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

### battleground.BorderVisual.DashesParams.shift

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

### battleground.BorderVisual.DashesParams.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.DashesParams"
}

### battleground.BorderVisual.Matrix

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

### battleground.BorderVisual.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

### battleground.BorderVisual.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

### battleground.BorderVisual.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

### battleground.BorderVisual.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

### battleground.BorderVisual.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

### battleground.BorderVisual.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

### battleground.BorderVisual.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Matrix"
}

### battleground.BorderVisual.ModelSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModelSetting(scale, spacing, color)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "color", 
    "scale", 
    "spacing"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.BorderVisual.ModelSetting._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.ModelSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.ModelSetting._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModelSetting object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.ModelSetting", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.ModelSetting._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModelSetting object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.ModelSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battleground.BorderVisual.ModelSetting.color

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

### battleground.BorderVisual.ModelSetting.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

### battleground.BorderVisual.ModelSetting.spacing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.ModelSetting"
}

### battleground.BorderVisual.SECTOR_EDGE_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "DANGER", 
    "NONE", 
    "SAFE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battleground.BorderVisual.Vector3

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

### battleground.BorderVisual.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### battleground.BorderVisual.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battleground.BorderVisual.Vector3"
}

### battleground.BorderVisual.VisualSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VisualSetting(modelPath, overTerrainHeight, modelSettings)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "modelPath", 
    "modelSettings", 
    "overTerrainHeight"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### battleground.BorderVisual.VisualSetting._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.VisualSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.VisualSetting._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VisualSetting object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.VisualSetting", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.VisualSetting._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VisualSetting object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "battleground.BorderVisual.VisualSetting", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### battleground.BorderVisual.VisualSetting.modelPath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

### battleground.BorderVisual.VisualSetting.modelSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

### battleground.BorderVisual.VisualSetting.overTerrainHeight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battleground.BorderVisual.VisualSetting"
}

### battleground.BorderVisual._readModelSetting

- Kind: function
- Signature: (ctx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "ctx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual._readVisualSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/battleground/BorderVisual.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battleground.BorderVisual.g_borderVisualSettings

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "modelPath", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "overTerrainHeight", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "modelSettings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.BorderVisual.VisualSetting"
}

### battleground.BorderVisual.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battleground.BorderVisual.viewitems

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battleground.BorderVisual.BorderVisual — DECLARES_METHOD → battleground.BorderVisual.BorderVisual._BorderVisual__getDashesParams (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual — DECLARES_METHOD → battleground.BorderVisual.BorderVisual.create (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual — DECLARES_METHOD → battleground.BorderVisual.BorderVisual.destroy (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual — DECLARES_METHOD → battleground.BorderVisual.BorderVisual.showState (Runtime class dictionary)
- battleground.BorderVisual.BorderVisual — INHERITS → __builtin__.object (Runtime class __bases__)
- battleground.BorderVisual.DashesParams — DECLARES_METHOD → battleground.BorderVisual.DashesParams._asdict (Runtime class dictionary)
- battleground.BorderVisual.DashesParams — DECLARES_METHOD → battleground.BorderVisual.DashesParams._make (Runtime class dictionary)
- battleground.BorderVisual.DashesParams — DECLARES_METHOD → battleground.BorderVisual.DashesParams._replace (Runtime class dictionary)
- battleground.BorderVisual.DashesParams — DECLARES_PROPERTY → battleground.BorderVisual.DashesParams.color (Runtime property descriptor)
- battleground.BorderVisual.DashesParams — DECLARES_PROPERTY → battleground.BorderVisual.DashesParams.offset (Runtime property descriptor)
- battleground.BorderVisual.DashesParams — DECLARES_PROPERTY → battleground.BorderVisual.DashesParams.shift (Runtime property descriptor)
- battleground.BorderVisual.DashesParams — DECLARES_PROPERTY → battleground.BorderVisual.DashesParams.size (Runtime property descriptor)
- battleground.BorderVisual.DashesParams — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.applyPoint (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.applyToAxis (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.applyToOrigin (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.applyV4Point (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.applyVector (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.get (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.getElement (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.invert (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.invertOrthonormal (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.lookAt (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.orthogonalProjection (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.perspectiveProjection (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.postMultiply (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.preMultiply (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.set (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setElement (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setIdentity (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setRotateX (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setRotateY (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setRotateYPR (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setRotateZ (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setScale (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setTranslate (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_METHOD → battleground.BorderVisual.Matrix.setZero (Runtime class dictionary)
- battleground.BorderVisual.Matrix — DECLARES_PROPERTY → battleground.BorderVisual.Matrix.determinant (Runtime property descriptor)
- battleground.BorderVisual.Matrix — DECLARES_PROPERTY → battleground.BorderVisual.Matrix.isMirrored (Runtime property descriptor)
- battleground.BorderVisual.Matrix — DECLARES_PROPERTY → battleground.BorderVisual.Matrix.pitch (Runtime property descriptor)
- battleground.BorderVisual.Matrix — DECLARES_PROPERTY → battleground.BorderVisual.Matrix.roll (Runtime property descriptor)
- battleground.BorderVisual.Matrix — DECLARES_PROPERTY → battleground.BorderVisual.Matrix.scale (Runtime property descriptor)
- battleground.BorderVisual.Matrix — DECLARES_PROPERTY → battleground.BorderVisual.Matrix.translation (Runtime property descriptor)
- battleground.BorderVisual.Matrix — DECLARES_PROPERTY → battleground.BorderVisual.Matrix.yaw (Runtime property descriptor)
- battleground.BorderVisual.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- battleground.BorderVisual.ModelSetting — DECLARES_METHOD → battleground.BorderVisual.ModelSetting._asdict (Runtime class dictionary)
- battleground.BorderVisual.ModelSetting — DECLARES_METHOD → battleground.BorderVisual.ModelSetting._make (Runtime class dictionary)
- battleground.BorderVisual.ModelSetting — DECLARES_METHOD → battleground.BorderVisual.ModelSetting._replace (Runtime class dictionary)
- battleground.BorderVisual.ModelSetting — DECLARES_PROPERTY → battleground.BorderVisual.ModelSetting.color (Runtime property descriptor)
- battleground.BorderVisual.ModelSetting — DECLARES_PROPERTY → battleground.BorderVisual.ModelSetting.scale (Runtime property descriptor)
- battleground.BorderVisual.ModelSetting — DECLARES_PROPERTY → battleground.BorderVisual.ModelSetting.spacing (Runtime property descriptor)
- battleground.BorderVisual.ModelSetting — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.BorderVisual.SECTOR_EDGE_STATE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.angle (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.cross2D (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.distSqrTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.distTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.dot (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.flatDistSqrTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.flatDistTo (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.getVector (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.isFinite (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.isZero (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.list (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.normalise (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.scale (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.set (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.setPitchYaw (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.setVector (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.signedAngle (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_METHOD → battleground.BorderVisual.Vector3.tuple (Runtime class dictionary)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.isReference (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.length (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.lengthSquared (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.pitch (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.x (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.y (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.yaw (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — DECLARES_PROPERTY → battleground.BorderVisual.Vector3.z (Runtime property descriptor)
- battleground.BorderVisual.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- battleground.BorderVisual.VisualSetting — DECLARES_METHOD → battleground.BorderVisual.VisualSetting._asdict (Runtime class dictionary)
- battleground.BorderVisual.VisualSetting — DECLARES_METHOD → battleground.BorderVisual.VisualSetting._make (Runtime class dictionary)
- battleground.BorderVisual.VisualSetting — DECLARES_METHOD → battleground.BorderVisual.VisualSetting._replace (Runtime class dictionary)
- battleground.BorderVisual.VisualSetting — DECLARES_PROPERTY → battleground.BorderVisual.VisualSetting.modelPath (Runtime property descriptor)
- battleground.BorderVisual.VisualSetting — DECLARES_PROPERTY → battleground.BorderVisual.VisualSetting.modelSettings (Runtime property descriptor)
- battleground.BorderVisual.VisualSetting — DECLARES_PROPERTY → battleground.BorderVisual.VisualSetting.overTerrainHeight (Runtime property descriptor)
- battleground.BorderVisual.VisualSetting — INHERITS → __builtin__.tuple (Runtime class __bases__)
- battleground.BorderVisual — EXPOSES_RUNTIME_INSTANCE → battleground.BorderVisual.VisualSetting (Instance found in module global namespace)
- battleground.BorderVisual — IMPORTS → BigWorld (Runtime module namespace reference)
- battleground.BorderVisual — IMPORTS → ResMgr (Runtime module namespace reference)
- battleground.BorderVisual — IMPORTS → items._xml (Runtime module namespace reference)
- battleground.BorderVisual — IMPORTS → math (Runtime module namespace reference)
- battleground.BorderVisual — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:50:37Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 93 relationships.
