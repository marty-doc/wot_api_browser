# ModelHitTester runtime API

- Module: ModelHitTester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:08:10Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### ModelHitTester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BigWorld", 
    "BoundingBoxManager", 
    "HitTesterManager", 
    "IS_BOT", 
    "IS_CLIENT", 
    "IS_DEVELOPMENT", 
    "IS_EDITOR", 
    "LOG_DEBUG", 
    "Matrix", 
    "ModelHitTester", 
    "ModelStatus", 
    "ReflectionMetaclass", 
    "SegmentCollisionResult", 
    "SoftException", 
    "Vector2", 
    "_logger", 
    "_xml", 
    "absolute_import", 
    "combineBBoxes", 
    "coneMayHitVolume", 
    "createBBoxManagerForModels", 
    "division", 
    "logging", 
    "math", 
    "namedtuple", 
    "segmentMayHitVehicle", 
    "segmentMayHitVolume", 
    "viewvalues", 
    "with_metaclass"
  ]
}

### ModelHitTester.BoundingBoxManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "activeBBox", 
    "crashedBBox", 
    "normalBBox", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ModelHitTester.BoundingBoxManager.activeBBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

### ModelHitTester.BoundingBoxManager.crashedBBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

### ModelHitTester.BoundingBoxManager.normalBBox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

### ModelHitTester.BoundingBoxManager.setStatus

- Kind: method
- Signature: (self, modelStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.BoundingBoxManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelStatus"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.HitTesterManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "CLIENT_CAPSULE_TAG", 
    "CLIENT_MODEL_TAG", 
    "CRASHED_MODEL_TAG", 
    "NORMAL_MODEL_TAG", 
    "SERVER_MODEL_TAG", 
    "_HitTesterManager__createHitTester", 
    "activeHitTester", 
    "crashedModelHitTester", 
    "initHitTesters", 
    "loadHitTesters", 
    "modelHitTester", 
    "save", 
    "setStatus"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ModelHitTester.HitTesterManager._HitTesterManager__createHitTester

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.HitTesterManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "section", 
      "modelTag"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.HitTesterManager.activeHitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.HitTesterManager"
}

### ModelHitTester.HitTesterManager.crashedModelHitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.HitTesterManager"
}

### ModelHitTester.HitTesterManager.initHitTesters

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.HitTesterManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dataSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.HitTesterManager.loadHitTesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.HitTesterManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.HitTesterManager.modelHitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.HitTesterManager"
}

### ModelHitTester.HitTesterManager.save

- Kind: method
- Signature: (self, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.HitTesterManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.HitTesterManager.setStatus

- Kind: method
- Signature: (self, modelStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.HitTesterManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "modelStatus"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.IS_BOT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ModelHitTester.IS_CLIENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ModelHitTester.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ModelHitTester.IS_EDITOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### ModelHitTester.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 82015, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### ModelHitTester.Matrix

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

### ModelHitTester.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.ModelHitTester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_ModelHitTester__bspModel", 
    "_ModelHitTester__bspModelDown", 
    "_ModelHitTester__bspModelName", 
    "_ModelHitTester__bspModelNameDown", 
    "_ModelHitTester__bspModelNameUp", 
    "_ModelHitTester__bspModelUp", 
    "_ModelHitTester__extraCapsuleScale", 
    "_ModelHitTester__getBspModel", 
    "bbox", 
    "bboxDown", 
    "bboxUp", 
    "bspModelName", 
    "extraCapsuleScale", 
    "getBspModel", 
    "getModel", 
    "isBspModelLoaded", 
    "loadBspModel", 
    "localAnyHitTest", 
    "localCollidesWithTriangle", 
    "localHitTest", 
    "localHitTestFull_debug", 
    "localNearestHitTest", 
    "localSphericHitTest", 
    "releaseBspModel", 
    "worldHitTest"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ModelHitTester.ModelHitTester._ModelHitTester__getBspModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.bspModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.extraCapsuleScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.getBspModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.getModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.isBspModelLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.loadBspModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.localAnyHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.localCollidesWithTriangle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "triangle", 
      "hitDir", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.localHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.localHitTestFull_debug

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.localNearestHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 243, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.localSphericHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "center", 
      "radius", 
      "outsidePolygonsOnly", 
      "allCollisions", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True", 
      "False", 
      "0"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.releaseBspModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelHitTester.worldHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "start", 
      "stop", 
      "worldMatrix", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.ModelStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "CRASHED", 
    "NORMAL"
  ], 
  "bases": []
}

### ModelHitTester.ReflectionMetaclass

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

type(object) -> the object's type
type(name, bases, dict) -> a new type

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "mro"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### ModelHitTester.SegmentCollisionResult

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

SegmentCollisionResult(dist, hitAngleCos, armor)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "armor", 
    "dist", 
    "hitAngleCos"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### ModelHitTester.SegmentCollisionResult._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.SegmentCollisionResult", 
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

### ModelHitTester.SegmentCollisionResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SegmentCollisionResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ModelHitTester.SegmentCollisionResult", 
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

### ModelHitTester.SegmentCollisionResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SegmentCollisionResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ModelHitTester.SegmentCollisionResult", 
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

### ModelHitTester.SegmentCollisionResult.armor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

### ModelHitTester.SegmentCollisionResult.dist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

### ModelHitTester.SegmentCollisionResult.hitAngleCos

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

### ModelHitTester.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### ModelHitTester.Vector2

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

### ModelHitTester.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### ModelHitTester.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### ModelHitTester.combineBBoxes

- Kind: function
- Signature: (bboxes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bboxes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.coneMayHitVolume

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "boundingRadius", 
      "center", 
      "segmentStart", 
      "segmentEnd", 
      "startDeviation", 
      "endDeviation", 
      "do2DTest"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.createBBoxManagerForModels

- Kind: function
- Signature: (hitTesterManagers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "hitTesterManagers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.namedtuple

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

### ModelHitTester.segmentMayHitVehicle

- Kind: function
- Signature: (vehicleDescr, segmentStart, segmentEnd, vehicleCenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDescr", 
      "segmentStart", 
      "segmentEnd", 
      "vehicleCenter"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 409, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.segmentMayHitVolume

- Kind: function
- Signature: (boundingRadius, center, segmentStart, segmentEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "boundingRadius", 
      "center", 
      "segmentStart", 
      "segmentEnd"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/ModelHitTester.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### ModelHitTester.viewvalues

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

### ModelHitTester.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "meta"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "scripts/common/py2to3/patched_future.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- ModelHitTester.BoundingBoxManager — DECLARES_METHOD → ModelHitTester.BoundingBoxManager.setStatus (Runtime class dictionary)
- ModelHitTester.BoundingBoxManager — DECLARES_PROPERTY → ModelHitTester.BoundingBoxManager.activeBBox (Runtime property descriptor)
- ModelHitTester.BoundingBoxManager — DECLARES_PROPERTY → ModelHitTester.BoundingBoxManager.crashedBBox (Runtime property descriptor)
- ModelHitTester.BoundingBoxManager — DECLARES_PROPERTY → ModelHitTester.BoundingBoxManager.normalBBox (Runtime property descriptor)
- ModelHitTester.BoundingBoxManager — INHERITS → __builtin__.object (Runtime class __bases__)
- ModelHitTester.HitTesterManager — DECLARES_METHOD → ModelHitTester.HitTesterManager._HitTesterManager__createHitTester (Runtime class dictionary)
- ModelHitTester.HitTesterManager — DECLARES_METHOD → ModelHitTester.HitTesterManager.initHitTesters (Runtime class dictionary)
- ModelHitTester.HitTesterManager — DECLARES_METHOD → ModelHitTester.HitTesterManager.loadHitTesters (Runtime class dictionary)
- ModelHitTester.HitTesterManager — DECLARES_METHOD → ModelHitTester.HitTesterManager.save (Runtime class dictionary)
- ModelHitTester.HitTesterManager — DECLARES_METHOD → ModelHitTester.HitTesterManager.setStatus (Runtime class dictionary)
- ModelHitTester.HitTesterManager — DECLARES_PROPERTY → ModelHitTester.HitTesterManager.activeHitTester (Runtime property descriptor)
- ModelHitTester.HitTesterManager — DECLARES_PROPERTY → ModelHitTester.HitTesterManager.crashedModelHitTester (Runtime property descriptor)
- ModelHitTester.HitTesterManager — DECLARES_PROPERTY → ModelHitTester.HitTesterManager.modelHitTester (Runtime property descriptor)
- ModelHitTester.HitTesterManager — INHERITS → __builtin__.object (Runtime class __bases__)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.applyPoint (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.applyToAxis (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.applyToOrigin (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.applyV4Point (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.applyVector (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.get (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.getElement (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.invert (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.invertOrthonormal (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.lookAt (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.orthogonalProjection (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.perspectiveProjection (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.postMultiply (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.preMultiply (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.set (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setElement (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setIdentity (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setRotateX (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setRotateY (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setRotateYPR (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setRotateZ (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setScale (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setTranslate (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_METHOD → ModelHitTester.Matrix.setZero (Runtime class dictionary)
- ModelHitTester.Matrix — DECLARES_PROPERTY → ModelHitTester.Matrix.determinant (Runtime property descriptor)
- ModelHitTester.Matrix — DECLARES_PROPERTY → ModelHitTester.Matrix.isMirrored (Runtime property descriptor)
- ModelHitTester.Matrix — DECLARES_PROPERTY → ModelHitTester.Matrix.pitch (Runtime property descriptor)
- ModelHitTester.Matrix — DECLARES_PROPERTY → ModelHitTester.Matrix.roll (Runtime property descriptor)
- ModelHitTester.Matrix — DECLARES_PROPERTY → ModelHitTester.Matrix.scale (Runtime property descriptor)
- ModelHitTester.Matrix — DECLARES_PROPERTY → ModelHitTester.Matrix.translation (Runtime property descriptor)
- ModelHitTester.Matrix — DECLARES_PROPERTY → ModelHitTester.Matrix.yaw (Runtime property descriptor)
- ModelHitTester.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester._ModelHitTester__getBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.getBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.getModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.isBspModelLoaded (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.loadBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.localAnyHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.localCollidesWithTriangle (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.localHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.localHitTestFull_debug (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.localNearestHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.localSphericHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.releaseBspModel (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_METHOD → ModelHitTester.ModelHitTester.worldHitTest (Runtime class dictionary)
- ModelHitTester.ModelHitTester — DECLARES_PROPERTY → ModelHitTester.ModelHitTester.bspModelName (Runtime property descriptor)
- ModelHitTester.ModelHitTester — DECLARES_PROPERTY → ModelHitTester.ModelHitTester.extraCapsuleScale (Runtime property descriptor)
- ModelHitTester.ModelHitTester — INHERITS → __builtin__.object (Runtime class __bases__)
- ModelHitTester.ReflectionMetaclass — INHERITS → __builtin__.object (Runtime class __bases__)
- ModelHitTester.SegmentCollisionResult — DECLARES_METHOD → ModelHitTester.SegmentCollisionResult._asdict (Runtime class dictionary)
- ModelHitTester.SegmentCollisionResult — DECLARES_METHOD → ModelHitTester.SegmentCollisionResult._make (Runtime class dictionary)
- ModelHitTester.SegmentCollisionResult — DECLARES_METHOD → ModelHitTester.SegmentCollisionResult._replace (Runtime class dictionary)
- ModelHitTester.SegmentCollisionResult — DECLARES_PROPERTY → ModelHitTester.SegmentCollisionResult.armor (Runtime property descriptor)
- ModelHitTester.SegmentCollisionResult — DECLARES_PROPERTY → ModelHitTester.SegmentCollisionResult.dist (Runtime property descriptor)
- ModelHitTester.SegmentCollisionResult — DECLARES_PROPERTY → ModelHitTester.SegmentCollisionResult.hitAngleCos (Runtime property descriptor)
- ModelHitTester.SegmentCollisionResult — INHERITS → __builtin__.tuple (Runtime class __bases__)
- ModelHitTester.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.angle (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.cross2D (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.distSqrTo (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.distTo (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.dot (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.flatDistSqrTo (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.flatDistTo (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.getVector (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.isFinite (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.list (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.normalise (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.scale (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.set (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.setPitchYaw (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.setVector (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.signedAngle (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_METHOD → ModelHitTester.Vector2.tuple (Runtime class dictionary)
- ModelHitTester.Vector2 — DECLARES_PROPERTY → ModelHitTester.Vector2.isReference (Runtime property descriptor)
- ModelHitTester.Vector2 — DECLARES_PROPERTY → ModelHitTester.Vector2.length (Runtime property descriptor)
- ModelHitTester.Vector2 — DECLARES_PROPERTY → ModelHitTester.Vector2.lengthSquared (Runtime property descriptor)
- ModelHitTester.Vector2 — DECLARES_PROPERTY → ModelHitTester.Vector2.x (Runtime property descriptor)
- ModelHitTester.Vector2 — DECLARES_PROPERTY → ModelHitTester.Vector2.y (Runtime property descriptor)
- ModelHitTester.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- ModelHitTester — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- ModelHitTester — IMPORTS → BigWorld (Runtime module namespace reference)
- ModelHitTester — IMPORTS → items._xml (Runtime module namespace reference)
- ModelHitTester — IMPORTS → logging (Runtime module namespace reference)
- ModelHitTester — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:08:10Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 99 relationships.
