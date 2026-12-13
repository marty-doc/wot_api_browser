# ModelHitTester runtime API

- Module: ModelHitTester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:39Z
- Symbols: 109
- Resources: 0

## Runtime symbols

### ModelHitTester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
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
  "attribute_count": 9, 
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
  "owner_class": "ModelHitTester.BoundingBoxManager"
}

### ModelHitTester.HitTesterManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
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
  "owner_class": "ModelHitTester.HitTesterManager"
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
  "owner_class": "ModelHitTester.HitTesterManager"
}

### ModelHitTester.HitTesterManager.loadHitTesters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.HitTesterManager"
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
  "owner_class": "ModelHitTester.HitTesterManager"
}

### ModelHitTester.HitTesterManager.setStatus

- Kind: method
- Signature: (self, modelStatus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.HitTesterManager"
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
  "callable": true
}

### ModelHitTester.Matrix

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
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
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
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
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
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
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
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
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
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
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
}

### ModelHitTester.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Matrix"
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
  "attribute_count": 29, 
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
  "owner_class": "ModelHitTester.ModelHitTester"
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
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.getModel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.isBspModelLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.loadBspModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.localAnyHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.localCollidesWithTriangle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.localHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.localHitTestFull_debug

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.localNearestHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.localSphericHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.releaseBspModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelHitTester.worldHitTest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "ModelHitTester.ModelHitTester"
}

### ModelHitTester.ModelStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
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
  "attribute_count": 31, 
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
  "attribute_count": 15, 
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
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

### ModelHitTester.SegmentCollisionResult._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new SegmentCollisionResult object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "ModelHitTester.SegmentCollisionResult"
}

### ModelHitTester.SegmentCollisionResult._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new SegmentCollisionResult object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "ModelHitTester.SegmentCollisionResult"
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
  "attribute_count": 3, 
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

### ModelHitTester.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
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
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
}

### ModelHitTester.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "ModelHitTester.Vector2"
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
  "callable": true
}

### ModelHitTester.coneMayHitVolume

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ModelHitTester.createBBoxManagerForModels

- Kind: function
- Signature: (hitTesterManagers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ModelHitTester.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ModelHitTester.segmentMayHitVehicle

- Kind: function
- Signature: (vehicleDescr, segmentStart, segmentEnd, vehicleCenter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ModelHitTester.segmentMayHitVolume

- Kind: function
- Signature: (boundingRadius, center, segmentStart, segmentEnd)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ModelHitTester.viewvalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### ModelHitTester.with_metaclass

- Kind: function
- Signature: (meta, *bases)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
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

- 2026-12-13T12:34:39Z | runtime_introspection | Read-only REPL inventory: 109 symbols and 98 relationships.
