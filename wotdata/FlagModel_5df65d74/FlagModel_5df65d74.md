# FlagModel runtime API

- Module: FlagModel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:00:45Z
- Symbols: 50
- Resources: 0

## Runtime symbols

### FlagModel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AnimationSequence", 
    "BigWorld", 
    "FlagModel", 
    "FlagSettings", 
    "Matrix", 
    "absolute_import", 
    "namedtuple"
  ]
}

### FlagModel.FlagModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "changeFlagColor", 
    "model", 
    "setupFlag", 
    "startFlagAnimation"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### FlagModel.FlagModel.changeFlagColor

- Kind: method
- Signature: (self, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlagModel.FlagModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlagModel.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlagModel.FlagModel.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagModel"
}

### FlagModel.FlagModel.setupFlag

- Kind: method
- Signature: (self, position, flagSettings, color)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlagModel.FlagModel", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "position", 
      "flagSettings", 
      "color"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlagModel.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlagModel.FlagModel.startFlagAnimation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlagModel.FlagModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/FlagModel.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### FlagModel.FlagSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

FlagSettings(flagCompounModel, flagAlias, flagAnim, flagBackgroundTex, flagEmblemTex, flagEmblemTexCoords, spaceID)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "flagAlias", 
    "flagAnim", 
    "flagBackgroundTex", 
    "flagCompounModel", 
    "flagEmblemTex", 
    "flagEmblemTexCoords", 
    "spaceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### FlagModel.FlagSettings._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "FlagModel.FlagSettings", 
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

### FlagModel.FlagSettings._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new FlagSettings object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "FlagModel.FlagSettings", 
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

### FlagModel.FlagSettings._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new FlagSettings object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "FlagModel.FlagSettings", 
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

### FlagModel.FlagSettings.flagAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

### FlagModel.FlagSettings.flagAnim

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

### FlagModel.FlagSettings.flagBackgroundTex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

### FlagModel.FlagSettings.flagCompounModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

### FlagModel.FlagSettings.flagEmblemTex

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

### FlagModel.FlagSettings.flagEmblemTexCoords

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

### FlagModel.FlagSettings.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.FlagSettings"
}

### FlagModel.Matrix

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

### FlagModel.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

### FlagModel.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

### FlagModel.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

### FlagModel.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

### FlagModel.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

### FlagModel.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "FlagModel.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### FlagModel.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "FlagModel.Matrix"
}

### FlagModel.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "FlagModel.Matrix"
}

### FlagModel.namedtuple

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- FlagModel.FlagModel — DECLARES_METHOD → FlagModel.FlagModel.changeFlagColor (Runtime class dictionary)
- FlagModel.FlagModel — DECLARES_METHOD → FlagModel.FlagModel.setupFlag (Runtime class dictionary)
- FlagModel.FlagModel — DECLARES_METHOD → FlagModel.FlagModel.startFlagAnimation (Runtime class dictionary)
- FlagModel.FlagModel — DECLARES_PROPERTY → FlagModel.FlagModel.model (Runtime property descriptor)
- FlagModel.FlagModel — INHERITS → __builtin__.object (Runtime class __bases__)
- FlagModel.FlagSettings — DECLARES_METHOD → FlagModel.FlagSettings._asdict (Runtime class dictionary)
- FlagModel.FlagSettings — DECLARES_METHOD → FlagModel.FlagSettings._make (Runtime class dictionary)
- FlagModel.FlagSettings — DECLARES_METHOD → FlagModel.FlagSettings._replace (Runtime class dictionary)
- FlagModel.FlagSettings — DECLARES_PROPERTY → FlagModel.FlagSettings.flagAlias (Runtime property descriptor)
- FlagModel.FlagSettings — DECLARES_PROPERTY → FlagModel.FlagSettings.flagAnim (Runtime property descriptor)
- FlagModel.FlagSettings — DECLARES_PROPERTY → FlagModel.FlagSettings.flagBackgroundTex (Runtime property descriptor)
- FlagModel.FlagSettings — DECLARES_PROPERTY → FlagModel.FlagSettings.flagCompounModel (Runtime property descriptor)
- FlagModel.FlagSettings — DECLARES_PROPERTY → FlagModel.FlagSettings.flagEmblemTex (Runtime property descriptor)
- FlagModel.FlagSettings — DECLARES_PROPERTY → FlagModel.FlagSettings.flagEmblemTexCoords (Runtime property descriptor)
- FlagModel.FlagSettings — DECLARES_PROPERTY → FlagModel.FlagSettings.spaceID (Runtime property descriptor)
- FlagModel.FlagSettings — INHERITS → __builtin__.tuple (Runtime class __bases__)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.applyPoint (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.applyToAxis (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.applyToOrigin (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.applyV4Point (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.applyVector (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.get (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.getElement (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.invert (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.invertOrthonormal (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.lookAt (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.orthogonalProjection (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.perspectiveProjection (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.postMultiply (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.preMultiply (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.set (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setElement (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setIdentity (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setRotateX (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setRotateY (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setRotateYPR (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setRotateZ (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setScale (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setTranslate (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_METHOD → FlagModel.Matrix.setZero (Runtime class dictionary)
- FlagModel.Matrix — DECLARES_PROPERTY → FlagModel.Matrix.determinant (Runtime property descriptor)
- FlagModel.Matrix — DECLARES_PROPERTY → FlagModel.Matrix.isMirrored (Runtime property descriptor)
- FlagModel.Matrix — DECLARES_PROPERTY → FlagModel.Matrix.pitch (Runtime property descriptor)
- FlagModel.Matrix — DECLARES_PROPERTY → FlagModel.Matrix.roll (Runtime property descriptor)
- FlagModel.Matrix — DECLARES_PROPERTY → FlagModel.Matrix.scale (Runtime property descriptor)
- FlagModel.Matrix — DECLARES_PROPERTY → FlagModel.Matrix.translation (Runtime property descriptor)
- FlagModel.Matrix — DECLARES_PROPERTY → FlagModel.Matrix.yaw (Runtime property descriptor)
- FlagModel.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- FlagModel — IMPORTS → AnimationSequence (Runtime module namespace reference)
- FlagModel — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:00:45Z | runtime_introspection | Read-only REPL inventory: 50 symbols and 50 relationships.
