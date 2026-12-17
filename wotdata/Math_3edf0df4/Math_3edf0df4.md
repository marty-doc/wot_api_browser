# Math runtime API

- Module: Math
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:45:29Z
- Symbols: 248
- Resources: 0

## Runtime symbols

### Math

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "FIRFilter", 
    "IFilter", 
    "Matrix", 
    "MatrixAnimation", 
    "MatrixInverse", 
    "MatrixKeyframeVector", 
    "MatrixProduct", 
    "MatrixProvider", 
    "OBB", 
    "Plane", 
    "PyCompoundOscillator", 
    "PyNoiseOscillator", 
    "PyOscillator", 
    "PyRandomNoiseOscillatorFlat", 
    "PyRandomNoiseOscillatorSpherical", 
    "RangeFilter", 
    "SMAFilter", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "Vector4Animation", 
    "Vector4Basic", 
    "Vector4Combiner", 
    "Vector4Distance", 
    "Vector4LFO", 
    "Vector4MatrixAdaptor", 
    "Vector4Morph", 
    "Vector4Product", 
    "Vector4Provider", 
    "Vector4Shader", 
    "Vector4Swizzle", 
    "Vector4Translation", 
    "VectorKeyframe", 
    "WGAdaptiveMatrixProvider", 
    "WGBoundMatrixProvider", 
    "WGClampMP", 
    "WGCombinedMP", 
    "WGInverseTransform", 
    "WGRelatedToTargetMP", 
    "WGReplayAwaredSmoothTranslationOnlyMP", 
    "WGSmoothTranslationOnlyMP", 
    "WGStrategicAreaViewMP", 
    "WGTerrainMP", 
    "WGTranslationOnlyMP", 
    "WGYawOnlyTransform", 
    "calcHullAngle", 
    "clampVector2Length", 
    "clampVector3", 
    "clampVector3Length", 
    "clampVector4Length", 
    "createIdentityMatrix", 
    "createRTMatrix", 
    "createRotationMatrix", 
    "createSRTMatrix", 
    "createTranslationMatrix", 
    "createVectorRotationMatrix", 
    "getZoneIdFromPosition", 
    "matrixScale", 
    "slerp"
  ]
}

### Math.FIRFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "add", 
    "reset", 
    "value"
  ], 
  "bases": [
    "Math.IFilter"
  ]
}

### Math.FIRFilter.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(self: Math.FIRFilter, arg0: Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "Math.FIRFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(self: Math.FIRFilter, arg0: Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Math.FIRFilter.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Math.FIRFilter) -> None


Attributes JSON:
{
  "owner_class": "Math.FIRFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Math.FIRFilter) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.FIRFilter.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.FIRFilter"
}

### Math.IFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.Matrix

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

### Math.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToAxis(self: Math.Matrix, arg0: int) -> Vector3\n\nThis method returns the axis represented by column n in the matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyToOrigin(self: Math.Matrix) -> Vector3\n\nThis method returns the translation of the matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4\n\nThis method transforms the passed in Vector4 by the matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3\n\nThis method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "get(self: Math.Matrix, arg0: int, arg1: int) -> float\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getElement(self: Math.Matrix, arg0: int, arg1: int) -> float\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invert(self: Math.Matrix) -> bool\n\nThis method sets the matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "invertOrthonormal(self: Math.Matrix) -> None\n\nThis method sets the orthonormal matrix to the inverse of itself.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method sets the matrix to a look-at matrix, useful as a view matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to an orthogonal projection matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None\n\nThis method sets the matrix to a perspective projection matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the passed in matrix by the existing one.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method multiplies the existing matrix by the passed in one.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None\n\nThis method sets the matrix from a MatrixProvider.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None\n\nThis method sets the element at column, row to the third parameter.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setIdentity(self: Math.Matrix) -> None\n\nThis method sets the matrix to the identity matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateX(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the X axis.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateY(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Y axis.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a rotation matrix given yaw, pitch and roll.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setRotateZ(self: Math.Matrix, arg0: float) -> None\n\nThis method sets the matrix to a rotation matrix around the Z axis.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setScale(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a scaling matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setTranslate(self: Math.Matrix, arg0: Vector3) -> None\n\nThis method sets the matrix to a translation matrix.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "Math.Matrix", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setZero(self: Math.Matrix) -> None\n\nThis method sets the matrix to all zeroes.\n", 
    "kind": "native_callable"
  }
}

### Math.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Matrix"
}

### Math.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Matrix"
}

### Math.MatrixAnimation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "keyframes", 
    "loop", 
    "time"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.MatrixAnimation.keyframes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixAnimation"
}

### Math.MatrixAnimation.loop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixAnimation"
}

### Math.MatrixAnimation.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixAnimation"
}

### Math.MatrixInverse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.MatrixInverse.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixInverse"
}

### Math.MatrixKeyframeVector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "back", 
    "pop_back", 
    "push_back"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.MatrixKeyframeVector.back

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

back(self: List[Tuple[float, Math.MatrixProvider]]) -> Tuple[float, Math.MatrixProvider]


Attributes JSON:
{
  "owner_class": "Math.MatrixKeyframeVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "back(self: List[Tuple[float, Math.MatrixProvider]]) -> Tuple[float, Math.MatrixProvider]\n", 
    "kind": "native_callable"
  }
}

### Math.MatrixKeyframeVector.pop_back

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop_back(self: List[Tuple[float, Math.MatrixProvider]]) -> None


Attributes JSON:
{
  "owner_class": "Math.MatrixKeyframeVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop_back(self: List[Tuple[float, Math.MatrixProvider]]) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.MatrixKeyframeVector.push_back

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

push_back(self: List[Tuple[float, Math.MatrixProvider]], arg0: Tuple[float, Math.MatrixProvider]) -> None


Attributes JSON:
{
  "owner_class": "Math.MatrixKeyframeVector", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "push_back(self: List[Tuple[float, Math.MatrixProvider]], arg0: Tuple[float, Math.MatrixProvider]) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.MatrixProduct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.MatrixProduct.a

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixProduct"
}

### Math.MatrixProduct.b

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.MatrixProduct"
}

### Math.MatrixProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.OBB

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "matrix"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.OBB.matrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.OBB"
}

### Math.Plane

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "init", 
    "intersectRay"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.Plane.init

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

init(self: Math.Plane, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method initialises the Plane


Attributes JSON:
{
  "owner_class": "Math.Plane", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "init(self: Math.Plane, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None\n\nThis method initialises the Plane\n", 
    "kind": "native_callable"
  }
}

### Math.Plane.intersectRay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

intersectRay(self: Math.Plane, arg0: Vector3, arg1: Vector3) -> Vector3

This method finds an intersection between a ray from source to dest and the plane


Attributes JSON:
{
  "owner_class": "Math.Plane", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "intersectRay(self: Math.Plane, arg0: Vector3, arg1: Vector3) -> Vector3\n\nThis method finds an intersection between a ray from source to dest and the plane\n", 
    "kind": "native_callable"
  }
}

### Math.PyCompoundOscillator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.PyNoiseOscillator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.PyOscillator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "applyImpulse", 
    "constraints", 
    "deviation", 
    "externalForce", 
    "reset", 
    "update", 
    "velocity"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.PyOscillator.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyImpulse(self: Math.PyOscillator, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "Math.PyOscillator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "applyImpulse(self: Math.PyOscillator, arg0: Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.PyOscillator.constraints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.deviation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.externalForce

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyOscillator.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Math.PyOscillator) -> None


Attributes JSON:
{
  "owner_class": "Math.PyOscillator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Math.PyOscillator) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.PyOscillator.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: Math.PyOscillator, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Math.PyOscillator", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "update(self: Math.PyOscillator, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.PyOscillator.velocity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.PyOscillator"
}

### Math.PyRandomNoiseOscillatorFlat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.PyRandomNoiseOscillatorSpherical

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Math.PyOscillator"
  ]
}

### Math.RangeFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "add", 
    "maxLength", 
    "reset", 
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.RangeFilter.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(self: Math.RangeFilter, arg0: Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "Math.RangeFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(self: Math.RangeFilter, arg0: Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Math.RangeFilter.maxLength

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.RangeFilter"
}

### Math.RangeFilter.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Math.RangeFilter) -> None


Attributes JSON:
{
  "owner_class": "Math.RangeFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Math.RangeFilter) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.RangeFilter.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.RangeFilter"
}

### Math.SMAFilter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "add", 
    "reset", 
    "value"
  ], 
  "bases": [
    "Math.FIRFilter"
  ]
}

### Math.SMAFilter.add

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

add(self: Math.SMAFilter, arg0: Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "Math.SMAFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "add(self: Math.SMAFilter, arg0: Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Math.SMAFilter.reset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

reset(self: Math.SMAFilter) -> None


Attributes JSON:
{
  "owner_class": "Math.SMAFilter", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "reset(self: Math.SMAFilter) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.SMAFilter.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.SMAFilter"
}

### Math.Vector2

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

### Math.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector2) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector2) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector2) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector2) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector2) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector2, arg0: float) -> Vector2\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector2, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector2, arg0: Vector2) -> bool\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector2, arg0: Vector2) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "Math.Vector2", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector2) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector2"
}

### Math.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector2"
}

### Math.Vector3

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

### Math.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "angle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the unsigned angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector3) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector3) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isZero(self: Math.Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector3) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector3) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector3, arg0: float) -> Vector3\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector3, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector3, arg0: Vector3) -> bool\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "signedAngle(self: Math.Vector3, arg0: Vector3) -> float\n\nThis method returns the signed angle between this vector and another.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "Math.Vector3", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector3) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector3"
}

### Math.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector3"
}

### Math.Vector4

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

### Math.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "cross2D(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "distTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance to the input vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "dot(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method performs a dot-product between the Vector and the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "flatDistTo(self: Math.Vector4, arg0: Vector4) -> float\n\nThis method returns the distance between the points on the XZ plane. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "getVector(self: Math.Vector4) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.isFinite

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isFinite(self: Math.Vector4) -> bool

This method returns False if any part of the Vector is NaN or +-inf.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "isFinite(self: Math.Vector4) -> bool\n\nThis method returns False if any part of the Vector is NaN or +-inf.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "list(self: Math.Vector4) -> BW::ScriptList\n\nThis method returns a list representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "normalise(self: Math.Vector4) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "scale(self: Math.Vector4, arg0: float) -> Vector4\n\nThis method scales the Vector by the given scalar.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "set(self: Math.Vector4, *args, **kwargs) -> None\n\nThis method sets the Vector to the given vector value.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None\n\nThis method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setVector(self: Math.Vector4, arg0: Vector4) -> bool\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "Math.Vector4", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "tuple(self: Math.Vector4) -> BW::ScriptTuple\n\nThis method returns a tuple representation of the vector.\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4"
}

### Math.Vector4Animation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "duration", 
    "keyframes", 
    "time"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Animation.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Animation"
}

### Math.Vector4Animation.keyframes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Animation"
}

### Math.Vector4Animation.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Animation"
}

### Math.Vector4Basic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Basic.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Basic"
}

### Math.Vector4Combiner

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ADD", 
    "DIVIDE", 
    "DOT", 
    "Fn", 
    "MAX", 
    "MIN", 
    "MULTIPLY", 
    "SUBTRACT", 
    "a", 
    "b", 
    "fn"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Combiner.a

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Combiner"
}

### Math.Vector4Combiner.b

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Combiner"
}

### Math.Vector4Combiner.fn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Combiner"
}

### Math.Vector4Distance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Distance.a

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Distance"
}

### Math.Vector4Distance.b

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Distance"
}

### Math.Vector4LFO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "SAWTOOTH", 
    "SINE", 
    "SQUARE", 
    "TRIANGLE", 
    "Waveform", 
    "amplitude", 
    "period", 
    "phase", 
    "time", 
    "waveform"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4LFO.amplitude

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.period

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.phase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4LFO.waveform

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4LFO"
}

### Math.Vector4MatrixAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "STYLE_LOOKAT", 
    "STYLE_LOOKAT_SCALEZ", 
    "STYLE_XYZ_SCALE", 
    "STYLE_XY_SCALE", 
    "STYLE_X_ROTATE", 
    "STYLE_Y_ROTATE", 
    "STYLE_Z_ROTATE", 
    "Style", 
    "position", 
    "source", 
    "style"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.Vector4MatrixAdaptor.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4MatrixAdaptor"
}

### Math.Vector4MatrixAdaptor.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4MatrixAdaptor"
}

### Math.Vector4MatrixAdaptor.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4MatrixAdaptor"
}

### Math.Vector4Morph

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "duration", 
    "target", 
    "time"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Morph.duration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Morph"
}

### Math.Vector4Morph.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Morph"
}

### Math.Vector4Morph.time

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Morph"
}

### Math.Vector4Product

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Product.a

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Product"
}

### Math.Vector4Product.b

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Product"
}

### Math.Vector4Provider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.Vector4Provider.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "Math.Vector4Provider"
}

### Math.Vector4Shader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "OP_ADD", 
    "OP_BIAS", 
    "OP_COMPLEMENT", 
    "OP_DIVIDE", 
    "OP_DOT", 
    "OP_MAX", 
    "OP_MIN", 
    "OP_MOVE", 
    "OP_MULTIPLY", 
    "OP_RECIPROCAL", 
    "OP_SGE", 
    "OP_SLT", 
    "OP_SUBTRACT", 
    "Op", 
    "addOp", 
    "getRegister"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Shader.addOp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addOp(self: Math.Vector4Shader, arg0: int, arg1: Math.Vector4Provider, arg2: Math.Vector4Provider, arg3: Math.Vector4Provider) -> None


Attributes JSON:
{
  "owner_class": "Math.Vector4Shader", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "addOp(self: Math.Vector4Shader, arg0: int, arg1: Math.Vector4Provider, arg2: Math.Vector4Provider, arg3: Math.Vector4Provider) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4Shader.getRegister

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getRegister(arg0: int) -> Math.Vector4Provider


Attributes JSON:
{
  "owner_class": "Math.Vector4Shader", 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getRegister(arg0: int) -> Math.Vector4Provider\n", 
    "kind": "native_callable"
  }
}

### Math.Vector4Swizzle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "w", 
    "x", 
    "y", 
    "z"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Swizzle.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Swizzle.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Swizzle.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Swizzle.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Swizzle"
}

### Math.Vector4Translation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.Vector4Provider"
  ]
}

### Math.Vector4Translation.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.Vector4Translation"
}

### Math.VectorKeyframe

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "append", 
    "clear", 
    "count", 
    "extend", 
    "insert", 
    "pop", 
    "remove"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

### Math.VectorKeyframe.append

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

append(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> None

Add an item to the end of the list


Attributes JSON:
{
  "owner_class": "Math.VectorKeyframe", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "append(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> None\n\nAdd an item to the end of the list\n", 
    "kind": "native_callable"
  }
}

### Math.VectorKeyframe.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clear(self: List[Tuple[float, Math.Vector4Provider]]) -> None

Clear the contents


Attributes JSON:
{
  "owner_class": "Math.VectorKeyframe", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "clear(self: List[Tuple[float, Math.Vector4Provider]]) -> None\n\nClear the contents\n", 
    "kind": "native_callable"
  }
}

### Math.VectorKeyframe.count

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

count(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> int

Return the number of times ``x`` appears in the list


Attributes JSON:
{
  "owner_class": "Math.VectorKeyframe", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "count(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> int\n\nReturn the number of times ``x`` appears in the list\n", 
    "kind": "native_callable"
  }
}

### Math.VectorKeyframe.extend

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

extend(*args, **kwargs)
Overloaded function.

1. extend(self: List[Tuple[float, Math.Vector4Provider]], L: List[Tuple[float, Math.Vector4Provider]]) -> None

Extend the list by appending all the items in the given list

2. extend(self: List[Tuple[float, Math.Vector4Provider]], L: iterable) -> None

Extend the list by appending all the items in the given list


Attributes JSON:
{
  "owner_class": "Math.VectorKeyframe", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "extend(*args, **kwargs)\nOverloaded function.\n\n1. extend(self: List[Tuple[float, Math.Vector4Provider]], L: List[Tuple[float, Math.Vector4Provider]]) -> None\n\nExtend the list by appending all the items in the given list\n\n2. extend(self: List[Tuple[float, Math.Vector4Provider]], L: iterable) -> None\n\nExtend the list by appending all the items in the given list\n", 
    "kind": "native_callable"
  }
}

### Math.VectorKeyframe.insert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

insert(self: List[Tuple[float, Math.Vector4Provider]], i: int, x: Tuple[float, Math.Vector4Provider]) -> None

Insert an item at a given position.


Attributes JSON:
{
  "owner_class": "Math.VectorKeyframe", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "insert(self: List[Tuple[float, Math.Vector4Provider]], i: int, x: Tuple[float, Math.Vector4Provider]) -> None\n\nInsert an item at a given position.\n", 
    "kind": "native_callable"
  }
}

### Math.VectorKeyframe.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

pop(*args, **kwargs)
Overloaded function.

1. pop(self: List[Tuple[float, Math.Vector4Provider]]) -> Tuple[float, Math.Vector4Provider]

Remove and return the last item

2. pop(self: List[Tuple[float, Math.Vector4Provider]], i: int) -> Tuple[float, Math.Vector4Provider]

Remove and return the item at index ``i``


Attributes JSON:
{
  "owner_class": "Math.VectorKeyframe", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "pop(*args, **kwargs)\nOverloaded function.\n\n1. pop(self: List[Tuple[float, Math.Vector4Provider]]) -> Tuple[float, Math.Vector4Provider]\n\nRemove and return the last item\n\n2. pop(self: List[Tuple[float, Math.Vector4Provider]], i: int) -> Tuple[float, Math.Vector4Provider]\n\nRemove and return the item at index ``i``\n", 
    "kind": "native_callable"
  }
}

### Math.VectorKeyframe.remove

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

remove(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> None

Remove the first item from the list whose value is x. It is an error if there is no such item.


Attributes JSON:
{
  "owner_class": "Math.VectorKeyframe", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "remove(self: List[Tuple[float, Math.Vector4Provider]], x: Tuple[float, Math.Vector4Provider]) -> None\n\nRemove the first item from the list whose value is x. It is an error if there is no such item.\n", 
    "kind": "native_callable"
  }
}

### Math.WGAdaptiveMatrixProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "setStaticTransform", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGAdaptiveMatrixProvider.setStaticTransform

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setStaticTransform(self: Math.WGAdaptiveMatrixProvider, arg0: Math.MatrixProvider) -> None


Attributes JSON:
{
  "owner_class": "Math.WGAdaptiveMatrixProvider", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "setStaticTransform(self: Math.WGAdaptiveMatrixProvider, arg0: Math.MatrixProvider) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.WGAdaptiveMatrixProvider.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGAdaptiveMatrixProvider"
}

### Math.WGBoundMatrixProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "maxBound", 
    "minBound", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGBoundMatrixProvider.maxBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGBoundMatrixProvider"
}

### Math.WGBoundMatrixProvider.minBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGBoundMatrixProvider"
}

### Math.WGBoundMatrixProvider.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGBoundMatrixProvider"
}

### Math.WGClampMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "max", 
    "min", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGClampMP.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGClampMP"
}

### Math.WGClampMP.min

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGClampMP"
}

### Math.WGClampMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGClampMP"
}

### Math.WGCombinedMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "rotationSrc", 
    "translationSrc"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGCombinedMP.rotationSrc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGCombinedMP"
}

### Math.WGCombinedMP.translationSrc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGCombinedMP"
}

### Math.WGInverseTransform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGInverseTransform.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGInverseTransform"
}

### Math.WGRelatedToTargetMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "source", 
    "target"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGRelatedToTargetMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGRelatedToTargetMP"
}

### Math.WGRelatedToTargetMP.target

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGRelatedToTargetMP"
}

### Math.WGReplayAwaredSmoothTranslationOnlyMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "Math.WGSmoothTranslationOnlyMP"
  ]
}

### Math.WGSmoothTranslationOnlyMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGSmoothTranslationOnlyMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGSmoothTranslationOnlyMP"
}

### Math.WGStrategicAreaViewMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "", 
    "baseScale", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGStrategicAreaViewMP.

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

(self: Math.WGStrategicAreaViewMP, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "Math.WGStrategicAreaViewMP", 
  "signature_details": {
    "callable_type": "__builtin__.instancemethod", 
    "doc_signature": "(self: Math.WGStrategicAreaViewMP, arg0: float) -> None\n", 
    "kind": "native_callable"
  }
}

### Math.WGStrategicAreaViewMP.baseScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGStrategicAreaViewMP"
}

### Math.WGStrategicAreaViewMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGStrategicAreaViewMP"
}

### Math.WGTerrainMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "offset", 
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGTerrainMP.offset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGTerrainMP"
}

### Math.WGTerrainMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGTerrainMP"
}

### Math.WGTranslationOnlyMP

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGTranslationOnlyMP.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGTranslationOnlyMP"
}

### Math.WGYawOnlyTransform

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "source"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### Math.WGYawOnlyTransform.source

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "Math.WGYawOnlyTransform"
}

### Math.calcHullAngle

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

calcHullAngle(arg0: Matrix, arg1: Vector3) -> float


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "calcHullAngle(arg0: Matrix, arg1: Vector3) -> float\n", 
    "kind": "native_callable"
  }
}

### Math.clampVector2Length

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clampVector2Length(vector: Vector2, minLength: float, maxLength: Optional[float] = None) -> Vector2


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "clampVector2Length(vector: Vector2, minLength: float, maxLength: Optional[float] = None) -> Vector2\n", 
    "kind": "native_callable"
  }
}

### Math.clampVector3

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clampVector3(arg0: Vector3, arg1: Vector3, arg2: Vector3) -> Vector3


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "clampVector3(arg0: Vector3, arg1: Vector3, arg2: Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Math.clampVector3Length

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clampVector3Length(vector: Vector3, minLength: float, maxLength: Optional[float] = None) -> Vector3


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "clampVector3Length(vector: Vector3, minLength: float, maxLength: Optional[float] = None) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Math.clampVector4Length

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

clampVector4Length(vector: Vector4, minLength: float, maxLength: Optional[float] = None) -> Vector4


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "clampVector4Length(vector: Vector4, minLength: float, maxLength: Optional[float] = None) -> Vector4\n", 
    "kind": "native_callable"
  }
}

### Math.createIdentityMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createIdentityMatrix() -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createIdentityMatrix() -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Math.createRTMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createRTMatrix(arg0: Vector3, arg1: Vector3) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createRTMatrix(arg0: Vector3, arg1: Vector3) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Math.createRotationMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createRotationMatrix(arg0: Vector3) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createRotationMatrix(arg0: Vector3) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Math.createSRTMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createSRTMatrix(arg0: Vector3, arg1: Vector3, arg2: Vector3) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createSRTMatrix(arg0: Vector3, arg1: Vector3, arg2: Vector3) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Math.createTranslationMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createTranslationMatrix(arg0: Vector3) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createTranslationMatrix(arg0: Vector3) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Math.createVectorRotationMatrix

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

createVectorRotationMatrix(arg0: Vector3, arg1: Vector3) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "createVectorRotationMatrix(arg0: Vector3, arg1: Vector3) -> Matrix\n", 
    "kind": "native_callable"
  }
}

### Math.getZoneIdFromPosition

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

getZoneIdFromPosition(arg0: Vector2, arg1: Vector2, arg2: Vector3) -> int


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "getZoneIdFromPosition(arg0: Vector2, arg1: Vector2, arg2: Vector3) -> int\n", 
    "kind": "native_callable"
  }
}

### Math.matrixScale

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

matrixScale(arg0: Vector3, arg1: Vector3) -> Vector3


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "matrixScale(arg0: Vector3, arg1: Vector3) -> Vector3\n", 
    "kind": "native_callable"
  }
}

### Math.slerp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

slerp(arg0: Matrix, arg1: Matrix, arg2: float) -> Matrix


Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "callable_type": "__builtin__.builtin_function_or_method", 
    "doc_signature": "slerp(arg0: Matrix, arg1: Matrix, arg2: float) -> Matrix\n", 
    "kind": "native_callable"
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- Math.FIRFilter — DECLARES_METHOD → Math.FIRFilter.add (Runtime class dictionary)
- Math.FIRFilter — DECLARES_METHOD → Math.FIRFilter.reset (Runtime class dictionary)
- Math.FIRFilter — DECLARES_PROPERTY → Math.FIRFilter.value (Runtime property descriptor)
- Math.FIRFilter — INHERITS → Math.IFilter (Runtime class __bases__)
- Math.IFilter — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.MatrixAnimation — DECLARES_PROPERTY → Math.MatrixAnimation.keyframes (Runtime property descriptor)
- Math.MatrixAnimation — DECLARES_PROPERTY → Math.MatrixAnimation.loop (Runtime property descriptor)
- Math.MatrixAnimation — DECLARES_PROPERTY → Math.MatrixAnimation.time (Runtime property descriptor)
- Math.MatrixAnimation — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.MatrixInverse — DECLARES_PROPERTY → Math.MatrixInverse.source (Runtime property descriptor)
- Math.MatrixInverse — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.MatrixKeyframeVector — DECLARES_METHOD → Math.MatrixKeyframeVector.back (Runtime class dictionary)
- Math.MatrixKeyframeVector — DECLARES_METHOD → Math.MatrixKeyframeVector.pop_back (Runtime class dictionary)
- Math.MatrixKeyframeVector — DECLARES_METHOD → Math.MatrixKeyframeVector.push_back (Runtime class dictionary)
- Math.MatrixKeyframeVector — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.MatrixProduct — DECLARES_PROPERTY → Math.MatrixProduct.a (Runtime property descriptor)
- Math.MatrixProduct — DECLARES_PROPERTY → Math.MatrixProduct.b (Runtime property descriptor)
- Math.MatrixProduct — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.MatrixProvider — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.applyPoint (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.applyToAxis (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.applyToOrigin (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.applyV4Point (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.applyVector (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.get (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.getElement (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.invert (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.invertOrthonormal (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.lookAt (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.orthogonalProjection (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.perspectiveProjection (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.postMultiply (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.preMultiply (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.set (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setElement (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setIdentity (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setRotateX (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setRotateY (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setRotateYPR (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setRotateZ (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setScale (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setTranslate (Runtime class dictionary)
- Math.Matrix — DECLARES_METHOD → Math.Matrix.setZero (Runtime class dictionary)
- Math.Matrix — DECLARES_PROPERTY → Math.Matrix.determinant (Runtime property descriptor)
- Math.Matrix — DECLARES_PROPERTY → Math.Matrix.isMirrored (Runtime property descriptor)
- Math.Matrix — DECLARES_PROPERTY → Math.Matrix.pitch (Runtime property descriptor)
- Math.Matrix — DECLARES_PROPERTY → Math.Matrix.roll (Runtime property descriptor)
- Math.Matrix — DECLARES_PROPERTY → Math.Matrix.scale (Runtime property descriptor)
- Math.Matrix — DECLARES_PROPERTY → Math.Matrix.translation (Runtime property descriptor)
- Math.Matrix — DECLARES_PROPERTY → Math.Matrix.yaw (Runtime property descriptor)
- Math.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.OBB — DECLARES_PROPERTY → Math.OBB.matrix (Runtime property descriptor)
- Math.OBB — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Plane — DECLARES_METHOD → Math.Plane.init (Runtime class dictionary)
- Math.Plane — DECLARES_METHOD → Math.Plane.intersectRay (Runtime class dictionary)
- Math.Plane — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.PyCompoundOscillator — INHERITS → Math.PyOscillator (Runtime class __bases__)
- Math.PyNoiseOscillator — INHERITS → Math.PyOscillator (Runtime class __bases__)
- Math.PyOscillator — DECLARES_METHOD → Math.PyOscillator.applyImpulse (Runtime class dictionary)
- Math.PyOscillator — DECLARES_METHOD → Math.PyOscillator.reset (Runtime class dictionary)
- Math.PyOscillator — DECLARES_METHOD → Math.PyOscillator.update (Runtime class dictionary)
- Math.PyOscillator — DECLARES_PROPERTY → Math.PyOscillator.constraints (Runtime property descriptor)
- Math.PyOscillator — DECLARES_PROPERTY → Math.PyOscillator.deviation (Runtime property descriptor)
- Math.PyOscillator — DECLARES_PROPERTY → Math.PyOscillator.externalForce (Runtime property descriptor)
- Math.PyOscillator — DECLARES_PROPERTY → Math.PyOscillator.velocity (Runtime property descriptor)
- Math.PyOscillator — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.PyRandomNoiseOscillatorFlat — INHERITS → Math.PyOscillator (Runtime class __bases__)
- Math.PyRandomNoiseOscillatorSpherical — INHERITS → Math.PyOscillator (Runtime class __bases__)
- Math.RangeFilter — DECLARES_METHOD → Math.RangeFilter.add (Runtime class dictionary)
- Math.RangeFilter — DECLARES_METHOD → Math.RangeFilter.reset (Runtime class dictionary)
- Math.RangeFilter — DECLARES_PROPERTY → Math.RangeFilter.maxLength (Runtime property descriptor)
- Math.RangeFilter — DECLARES_PROPERTY → Math.RangeFilter.value (Runtime property descriptor)
- Math.RangeFilter — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.SMAFilter — DECLARES_METHOD → Math.SMAFilter.add (Runtime class dictionary)
- Math.SMAFilter — DECLARES_METHOD → Math.SMAFilter.reset (Runtime class dictionary)
- Math.SMAFilter — DECLARES_PROPERTY → Math.SMAFilter.value (Runtime property descriptor)
- Math.SMAFilter — INHERITS → Math.FIRFilter (Runtime class __bases__)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.angle (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.cross2D (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.distSqrTo (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.distTo (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.dot (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.flatDistSqrTo (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.flatDistTo (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.getVector (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.isFinite (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.list (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.normalise (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.scale (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.set (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.setPitchYaw (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.setVector (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.signedAngle (Runtime class dictionary)
- Math.Vector2 — DECLARES_METHOD → Math.Vector2.tuple (Runtime class dictionary)
- Math.Vector2 — DECLARES_PROPERTY → Math.Vector2.isReference (Runtime property descriptor)
- Math.Vector2 — DECLARES_PROPERTY → Math.Vector2.length (Runtime property descriptor)
- Math.Vector2 — DECLARES_PROPERTY → Math.Vector2.lengthSquared (Runtime property descriptor)
- Math.Vector2 — DECLARES_PROPERTY → Math.Vector2.x (Runtime property descriptor)
- Math.Vector2 — DECLARES_PROPERTY → Math.Vector2.y (Runtime property descriptor)
- Math.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.angle (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.cross2D (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.distSqrTo (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.distTo (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.dot (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.flatDistSqrTo (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.flatDistTo (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.getVector (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.isFinite (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.isZero (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.list (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.normalise (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.scale (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.set (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.setPitchYaw (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.setVector (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.signedAngle (Runtime class dictionary)
- Math.Vector3 — DECLARES_METHOD → Math.Vector3.tuple (Runtime class dictionary)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.isReference (Runtime property descriptor)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.length (Runtime property descriptor)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.lengthSquared (Runtime property descriptor)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.pitch (Runtime property descriptor)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.x (Runtime property descriptor)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.y (Runtime property descriptor)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.yaw (Runtime property descriptor)
- Math.Vector3 — DECLARES_PROPERTY → Math.Vector3.z (Runtime property descriptor)
- Math.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector4Animation — DECLARES_PROPERTY → Math.Vector4Animation.duration (Runtime property descriptor)
- Math.Vector4Animation — DECLARES_PROPERTY → Math.Vector4Animation.keyframes (Runtime property descriptor)
- Math.Vector4Animation — DECLARES_PROPERTY → Math.Vector4Animation.time (Runtime property descriptor)
- Math.Vector4Animation — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Basic — DECLARES_PROPERTY → Math.Vector4Basic.value (Runtime property descriptor)
- Math.Vector4Basic — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Combiner — DECLARES_PROPERTY → Math.Vector4Combiner.a (Runtime property descriptor)
- Math.Vector4Combiner — DECLARES_PROPERTY → Math.Vector4Combiner.b (Runtime property descriptor)
- Math.Vector4Combiner — DECLARES_PROPERTY → Math.Vector4Combiner.fn (Runtime property descriptor)
- Math.Vector4Combiner — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Distance — DECLARES_PROPERTY → Math.Vector4Distance.a (Runtime property descriptor)
- Math.Vector4Distance — DECLARES_PROPERTY → Math.Vector4Distance.b (Runtime property descriptor)
- Math.Vector4Distance — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4LFO — DECLARES_PROPERTY → Math.Vector4LFO.amplitude (Runtime property descriptor)
- Math.Vector4LFO — DECLARES_PROPERTY → Math.Vector4LFO.period (Runtime property descriptor)
- Math.Vector4LFO — DECLARES_PROPERTY → Math.Vector4LFO.phase (Runtime property descriptor)
- Math.Vector4LFO — DECLARES_PROPERTY → Math.Vector4LFO.time (Runtime property descriptor)
- Math.Vector4LFO — DECLARES_PROPERTY → Math.Vector4LFO.waveform (Runtime property descriptor)
- Math.Vector4LFO — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4MatrixAdaptor — DECLARES_PROPERTY → Math.Vector4MatrixAdaptor.position (Runtime property descriptor)
- Math.Vector4MatrixAdaptor — DECLARES_PROPERTY → Math.Vector4MatrixAdaptor.source (Runtime property descriptor)
- Math.Vector4MatrixAdaptor — DECLARES_PROPERTY → Math.Vector4MatrixAdaptor.style (Runtime property descriptor)
- Math.Vector4MatrixAdaptor — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.Vector4Morph — DECLARES_PROPERTY → Math.Vector4Morph.duration (Runtime property descriptor)
- Math.Vector4Morph — DECLARES_PROPERTY → Math.Vector4Morph.target (Runtime property descriptor)
- Math.Vector4Morph — DECLARES_PROPERTY → Math.Vector4Morph.time (Runtime property descriptor)
- Math.Vector4Morph — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Product — DECLARES_PROPERTY → Math.Vector4Product.a (Runtime property descriptor)
- Math.Vector4Product — DECLARES_PROPERTY → Math.Vector4Product.b (Runtime property descriptor)
- Math.Vector4Product — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Provider — DECLARES_PROPERTY → Math.Vector4Provider.value (Runtime property descriptor)
- Math.Vector4Provider — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.Vector4Shader — DECLARES_METHOD → Math.Vector4Shader.addOp (Runtime class dictionary)
- Math.Vector4Shader — DECLARES_METHOD → Math.Vector4Shader.getRegister (Runtime class dictionary)
- Math.Vector4Shader — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Swizzle — DECLARES_PROPERTY → Math.Vector4Swizzle.w (Runtime property descriptor)
- Math.Vector4Swizzle — DECLARES_PROPERTY → Math.Vector4Swizzle.x (Runtime property descriptor)
- Math.Vector4Swizzle — DECLARES_PROPERTY → Math.Vector4Swizzle.y (Runtime property descriptor)
- Math.Vector4Swizzle — DECLARES_PROPERTY → Math.Vector4Swizzle.z (Runtime property descriptor)
- Math.Vector4Swizzle — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4Translation — DECLARES_PROPERTY → Math.Vector4Translation.source (Runtime property descriptor)
- Math.Vector4Translation — INHERITS → Math.Vector4Provider (Runtime class __bases__)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.cross2D (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.distSqrTo (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.distTo (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.dot (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.flatDistSqrTo (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.flatDistTo (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.getVector (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.isFinite (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.list (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.normalise (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.scale (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.set (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.setPitchYaw (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.setVector (Runtime class dictionary)
- Math.Vector4 — DECLARES_METHOD → Math.Vector4.tuple (Runtime class dictionary)
- Math.Vector4 — DECLARES_PROPERTY → Math.Vector4.isReference (Runtime property descriptor)
- Math.Vector4 — DECLARES_PROPERTY → Math.Vector4.length (Runtime property descriptor)
- Math.Vector4 — DECLARES_PROPERTY → Math.Vector4.lengthSquared (Runtime property descriptor)
- Math.Vector4 — DECLARES_PROPERTY → Math.Vector4.w (Runtime property descriptor)
- Math.Vector4 — DECLARES_PROPERTY → Math.Vector4.x (Runtime property descriptor)
- Math.Vector4 — DECLARES_PROPERTY → Math.Vector4.y (Runtime property descriptor)
- Math.Vector4 — DECLARES_PROPERTY → Math.Vector4.z (Runtime property descriptor)
- Math.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.VectorKeyframe — DECLARES_METHOD → Math.VectorKeyframe.append (Runtime class dictionary)
- Math.VectorKeyframe — DECLARES_METHOD → Math.VectorKeyframe.clear (Runtime class dictionary)
- Math.VectorKeyframe — DECLARES_METHOD → Math.VectorKeyframe.count (Runtime class dictionary)
- Math.VectorKeyframe — DECLARES_METHOD → Math.VectorKeyframe.extend (Runtime class dictionary)
- Math.VectorKeyframe — DECLARES_METHOD → Math.VectorKeyframe.insert (Runtime class dictionary)
- Math.VectorKeyframe — DECLARES_METHOD → Math.VectorKeyframe.pop (Runtime class dictionary)
- Math.VectorKeyframe — DECLARES_METHOD → Math.VectorKeyframe.remove (Runtime class dictionary)
- Math.VectorKeyframe — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- Math.WGAdaptiveMatrixProvider — DECLARES_METHOD → Math.WGAdaptiveMatrixProvider.setStaticTransform (Runtime class dictionary)
- Math.WGAdaptiveMatrixProvider — DECLARES_PROPERTY → Math.WGAdaptiveMatrixProvider.target (Runtime property descriptor)
- Math.WGAdaptiveMatrixProvider — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGBoundMatrixProvider — DECLARES_PROPERTY → Math.WGBoundMatrixProvider.maxBound (Runtime property descriptor)
- Math.WGBoundMatrixProvider — DECLARES_PROPERTY → Math.WGBoundMatrixProvider.minBound (Runtime property descriptor)
- Math.WGBoundMatrixProvider — DECLARES_PROPERTY → Math.WGBoundMatrixProvider.source (Runtime property descriptor)
- Math.WGBoundMatrixProvider — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGClampMP — DECLARES_PROPERTY → Math.WGClampMP.max (Runtime property descriptor)
- Math.WGClampMP — DECLARES_PROPERTY → Math.WGClampMP.min (Runtime property descriptor)
- Math.WGClampMP — DECLARES_PROPERTY → Math.WGClampMP.source (Runtime property descriptor)
- Math.WGClampMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGCombinedMP — DECLARES_PROPERTY → Math.WGCombinedMP.rotationSrc (Runtime property descriptor)
- Math.WGCombinedMP — DECLARES_PROPERTY → Math.WGCombinedMP.translationSrc (Runtime property descriptor)
- Math.WGCombinedMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGInverseTransform — DECLARES_PROPERTY → Math.WGInverseTransform.source (Runtime property descriptor)
- Math.WGInverseTransform — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGRelatedToTargetMP — DECLARES_PROPERTY → Math.WGRelatedToTargetMP.source (Runtime property descriptor)
- Math.WGRelatedToTargetMP — DECLARES_PROPERTY → Math.WGRelatedToTargetMP.target (Runtime property descriptor)
- Math.WGRelatedToTargetMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGReplayAwaredSmoothTranslationOnlyMP — INHERITS → Math.WGSmoothTranslationOnlyMP (Runtime class __bases__)
- Math.WGSmoothTranslationOnlyMP — DECLARES_PROPERTY → Math.WGSmoothTranslationOnlyMP.source (Runtime property descriptor)
- Math.WGSmoothTranslationOnlyMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGStrategicAreaViewMP — DECLARES_METHOD → Math.WGStrategicAreaViewMP. (Runtime class dictionary)
- Math.WGStrategicAreaViewMP — DECLARES_PROPERTY → Math.WGStrategicAreaViewMP.baseScale (Runtime property descriptor)
- Math.WGStrategicAreaViewMP — DECLARES_PROPERTY → Math.WGStrategicAreaViewMP.source (Runtime property descriptor)
- Math.WGStrategicAreaViewMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGTerrainMP — DECLARES_PROPERTY → Math.WGTerrainMP.offset (Runtime property descriptor)
- Math.WGTerrainMP — DECLARES_PROPERTY → Math.WGTerrainMP.source (Runtime property descriptor)
- Math.WGTerrainMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGTranslationOnlyMP — DECLARES_PROPERTY → Math.WGTranslationOnlyMP.source (Runtime property descriptor)
- Math.WGTranslationOnlyMP — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- Math.WGYawOnlyTransform — DECLARES_PROPERTY → Math.WGYawOnlyTransform.source (Runtime property descriptor)
- Math.WGYawOnlyTransform — INHERITS → Math.MatrixProvider (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:45:29Z | runtime_introspection | Read-only REPL inventory: 248 symbols and 233 relationships.
