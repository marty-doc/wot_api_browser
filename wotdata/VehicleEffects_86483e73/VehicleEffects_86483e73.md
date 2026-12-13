# VehicleEffects runtime API

- Module: VehicleEffects
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:32Z
- Symbols: 122
- Resources: 0

## Runtime symbols

### VehicleEffects

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "DUMMY_NODE_PREFIX", 
    "DamageFromShotDecoder", 
    "HitEffectMapping", 
    "HitParamsEncoder", 
    "LOG_CODEPOINT_WARNING", 
    "LOG_DEBUG_DEV", 
    "MAX_FALLBACK_CHECK_DISTANCE", 
    "Matrix", 
    "Physics", 
    "RepaintParams", 
    "TankPartIndexes", 
    "TankPartNames", 
    "VEHICLE_HIT_EFFECT", 
    "Vector3", 
    "Vector4", 
    "absolute_import", 
    "cgf_network", 
    "decodeSegment", 
    "getComponentIndexFromEncodedSegment", 
    "namedtuple", 
    "typing", 
    "vehicles"
  ]
}

### VehicleEffects.DUMMY_NODE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### VehicleEffects.DamageFromShotDecoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ShotPoint", 
    "_ENCODED_SEGMENT_BITS", 
    "_PRIMARY_COLLISION_INDEX", 
    "collideHitPoint", 
    "convertComponentIndex", 
    "convertDynCollisionToParentCtx", 
    "encodeHitPoint", 
    "getNetworkIDFromEncodedHitPoint", 
    "getPartIndexByNetworkID", 
    "getPartName", 
    "hasDamaged", 
    "parseDamageStickerHitPoint", 
    "parseHitPoint", 
    "parseHitPoints"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleEffects.DamageFromShotDecoder.collideHitPoint

- Kind: method
- Signature: (cls, compIdx, startPoint, endPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.convertComponentIndex

- Kind: method
- Signature: (compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.convertDynCollisionToParentCtx

- Kind: method
- Signature: (cls, collisionRes, compIdx, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.encodeHitPoint

- Kind: method
- Signature: (cls, hitPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint

- Kind: method
- Signature: (cls, code)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.getPartIndexByNetworkID

- Kind: method
- Signature: (cls, spaceID, networkID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.getPartName

- Kind: method
- Signature: (partIndex, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.hasDamaged

- Kind: method
- Signature: (vehicleHitEffectCode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.parseDamageStickerHitPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.parseHitPoint

- Kind: method
- Signature: (cls, hitPoint, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.DamageFromShotDecoder.parseHitPoints

- Kind: method
- Signature: (cls, hitPoints, collisionComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.DamageFromShotDecoder"
}

### VehicleEffects.HitEffectMapping

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

HitEffectMapping(componentName, hitTester)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "componentName", 
    "hitTester"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### VehicleEffects.HitEffectMapping._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitEffectMapping"
}

### VehicleEffects.HitEffectMapping._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new HitEffectMapping object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitEffectMapping"
}

### VehicleEffects.HitEffectMapping._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new HitEffectMapping object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitEffectMapping"
}

### VehicleEffects.HitEffectMapping.componentName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.HitEffectMapping"
}

### VehicleEffects.HitEffectMapping.hitTester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.HitEffectMapping"
}

### VehicleEffects.HitParamsEncoder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "INVALID_HIT_PARAMS", 
    "decode", 
    "encode", 
    "getHitType", 
    "getPrefabEffIndex", 
    "setHitType", 
    "setPrefabEffIndex"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleEffects.HitParamsEncoder.decode

- Kind: method
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitParamsEncoder"
}

### VehicleEffects.HitParamsEncoder.encode

- Kind: method
- Signature: (cls, hitType, shellType, caliber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitParamsEncoder"
}

### VehicleEffects.HitParamsEncoder.getHitType

- Kind: method
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitParamsEncoder"
}

### VehicleEffects.HitParamsEncoder.getPrefabEffIndex

- Kind: method
- Signature: (params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitParamsEncoder"
}

### VehicleEffects.HitParamsEncoder.setHitType

- Kind: method
- Signature: (params, hitType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitParamsEncoder"
}

### VehicleEffects.HitParamsEncoder.setPrefabEffIndex

- Kind: method
- Signature: (params, prefabEffIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.HitParamsEncoder"
}

### VehicleEffects.LOG_CODEPOINT_WARNING

- Kind: function
- Signature: (*kargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleEffects.LOG_DEBUG_DEV

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleEffects.MAX_FALLBACK_CHECK_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### VehicleEffects.Matrix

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

### VehicleEffects.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Matrix"
}

### VehicleEffects.RepaintParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getRepaintParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleEffects.RepaintParams.getRepaintParams

- Kind: method
- Signature: (vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.RepaintParams"
}

### VehicleEffects.TankPartIndexes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleEffects.TankPartIndexes.getName

- Kind: method
- Signature: (idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.TankPartIndexes"
}

### VehicleEffects.TankPartNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getActualNodeNameByPartName", 
    "getIdx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### VehicleEffects.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.TankPartNames"
}

### VehicleEffects.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.TankPartNames"
}

### VehicleEffects.VEHICLE_HIT_EFFECT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ARMOR_NOT_PIERCED", 
    "ARMOR_PIERCED", 
    "ARMOR_PIERCED_DEVICE_DAMAGED", 
    "ARMOR_PIERCED_NO_DAMAGE", 
    "CRITICAL_HIT", 
    "FINAL_RICOCHET", 
    "INTERMEDIATE_RICOCHET", 
    "INVALID", 
    "MAX_CODE", 
    "PIERCED_DAMAGED_HITS", 
    "PIERCED_HITS", 
    "RICOCHETS", 
    "_GROUP_MAPPING", 
    "getEffectGroup"
  ], 
  "bases": []
}

### VehicleEffects.VEHICLE_HIT_EFFECT.getEffectGroup

- Kind: method
- Signature: (cls, hitEffect)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleEffects.VEHICLE_HIT_EFFECT"
}

### VehicleEffects.Vector3

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 54, 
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

### VehicleEffects.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Vector3"
}

### VehicleEffects.Vector4

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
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

### VehicleEffects.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleEffects.Vector4"
}

### VehicleEffects.decodeSegment

- Kind: function
- Signature: (segment, bbox)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleEffects.getComponentIndexFromEncodedSegment

- Kind: function
- Signature: (segment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### VehicleEffects.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.collideHitPoint (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.convertComponentIndex (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.convertDynCollisionToParentCtx (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.encodeHitPoint (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.getNetworkIDFromEncodedHitPoint (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.getPartIndexByNetworkID (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.getPartName (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.hasDamaged (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.parseDamageStickerHitPoint (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.parseHitPoint (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — DECLARES_METHOD → VehicleEffects.DamageFromShotDecoder.parseHitPoints (Runtime class dictionary)
- VehicleEffects.DamageFromShotDecoder — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleEffects.HitEffectMapping — DECLARES_METHOD → VehicleEffects.HitEffectMapping._asdict (Runtime class dictionary)
- VehicleEffects.HitEffectMapping — DECLARES_METHOD → VehicleEffects.HitEffectMapping._make (Runtime class dictionary)
- VehicleEffects.HitEffectMapping — DECLARES_METHOD → VehicleEffects.HitEffectMapping._replace (Runtime class dictionary)
- VehicleEffects.HitEffectMapping — DECLARES_PROPERTY → VehicleEffects.HitEffectMapping.componentName (Runtime property descriptor)
- VehicleEffects.HitEffectMapping — DECLARES_PROPERTY → VehicleEffects.HitEffectMapping.hitTester (Runtime property descriptor)
- VehicleEffects.HitEffectMapping — INHERITS → __builtin__.tuple (Runtime class __bases__)
- VehicleEffects.HitParamsEncoder — DECLARES_METHOD → VehicleEffects.HitParamsEncoder.decode (Runtime class dictionary)
- VehicleEffects.HitParamsEncoder — DECLARES_METHOD → VehicleEffects.HitParamsEncoder.encode (Runtime class dictionary)
- VehicleEffects.HitParamsEncoder — DECLARES_METHOD → VehicleEffects.HitParamsEncoder.getHitType (Runtime class dictionary)
- VehicleEffects.HitParamsEncoder — DECLARES_METHOD → VehicleEffects.HitParamsEncoder.getPrefabEffIndex (Runtime class dictionary)
- VehicleEffects.HitParamsEncoder — DECLARES_METHOD → VehicleEffects.HitParamsEncoder.setHitType (Runtime class dictionary)
- VehicleEffects.HitParamsEncoder — DECLARES_METHOD → VehicleEffects.HitParamsEncoder.setPrefabEffIndex (Runtime class dictionary)
- VehicleEffects.HitParamsEncoder — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.applyPoint (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.applyToAxis (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.applyToOrigin (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.applyV4Point (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.applyVector (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.get (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.getElement (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.invert (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.invertOrthonormal (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.lookAt (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.orthogonalProjection (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.perspectiveProjection (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.postMultiply (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.preMultiply (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.set (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setElement (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setIdentity (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setRotateX (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setRotateY (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setRotateYPR (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setRotateZ (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setScale (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setTranslate (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_METHOD → VehicleEffects.Matrix.setZero (Runtime class dictionary)
- VehicleEffects.Matrix — DECLARES_PROPERTY → VehicleEffects.Matrix.determinant (Runtime property descriptor)
- VehicleEffects.Matrix — DECLARES_PROPERTY → VehicleEffects.Matrix.isMirrored (Runtime property descriptor)
- VehicleEffects.Matrix — DECLARES_PROPERTY → VehicleEffects.Matrix.pitch (Runtime property descriptor)
- VehicleEffects.Matrix — DECLARES_PROPERTY → VehicleEffects.Matrix.roll (Runtime property descriptor)
- VehicleEffects.Matrix — DECLARES_PROPERTY → VehicleEffects.Matrix.scale (Runtime property descriptor)
- VehicleEffects.Matrix — DECLARES_PROPERTY → VehicleEffects.Matrix.translation (Runtime property descriptor)
- VehicleEffects.Matrix — DECLARES_PROPERTY → VehicleEffects.Matrix.yaw (Runtime property descriptor)
- VehicleEffects.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- VehicleEffects.RepaintParams — DECLARES_METHOD → VehicleEffects.RepaintParams.getRepaintParams (Runtime class dictionary)
- VehicleEffects.RepaintParams — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleEffects.TankPartIndexes — DECLARES_METHOD → VehicleEffects.TankPartIndexes.getName (Runtime class dictionary)
- VehicleEffects.TankPartIndexes — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleEffects.TankPartNames — DECLARES_METHOD → VehicleEffects.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- VehicleEffects.TankPartNames — DECLARES_METHOD → VehicleEffects.TankPartNames.getIdx (Runtime class dictionary)
- VehicleEffects.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleEffects.VEHICLE_HIT_EFFECT — DECLARES_METHOD → VehicleEffects.VEHICLE_HIT_EFFECT.getEffectGroup (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.angle (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.cross2D (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.distSqrTo (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.distTo (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.dot (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.flatDistSqrTo (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.flatDistTo (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.getVector (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.isZero (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.list (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.normalise (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.scale (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.set (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.setPitchYaw (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.setVector (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.signedAngle (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_METHOD → VehicleEffects.Vector3.tuple (Runtime class dictionary)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.isReference (Runtime property descriptor)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.length (Runtime property descriptor)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.lengthSquared (Runtime property descriptor)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.pitch (Runtime property descriptor)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.x (Runtime property descriptor)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.y (Runtime property descriptor)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.yaw (Runtime property descriptor)
- VehicleEffects.Vector3 — DECLARES_PROPERTY → VehicleEffects.Vector3.z (Runtime property descriptor)
- VehicleEffects.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.cross2D (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.distSqrTo (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.distTo (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.dot (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.flatDistSqrTo (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.flatDistTo (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.getVector (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.list (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.normalise (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.scale (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.set (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.setPitchYaw (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.setVector (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_METHOD → VehicleEffects.Vector4.tuple (Runtime class dictionary)
- VehicleEffects.Vector4 — DECLARES_PROPERTY → VehicleEffects.Vector4.isReference (Runtime property descriptor)
- VehicleEffects.Vector4 — DECLARES_PROPERTY → VehicleEffects.Vector4.length (Runtime property descriptor)
- VehicleEffects.Vector4 — DECLARES_PROPERTY → VehicleEffects.Vector4.lengthSquared (Runtime property descriptor)
- VehicleEffects.Vector4 — DECLARES_PROPERTY → VehicleEffects.Vector4.w (Runtime property descriptor)
- VehicleEffects.Vector4 — DECLARES_PROPERTY → VehicleEffects.Vector4.x (Runtime property descriptor)
- VehicleEffects.Vector4 — DECLARES_PROPERTY → VehicleEffects.Vector4.y (Runtime property descriptor)
- VehicleEffects.Vector4 — DECLARES_PROPERTY → VehicleEffects.Vector4.z (Runtime property descriptor)
- VehicleEffects.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- VehicleEffects — IMPORTS → Physics (Runtime module namespace reference)
- VehicleEffects — IMPORTS → cgf_network (Runtime module namespace reference)
- VehicleEffects — IMPORTS → items.vehicles (Runtime module namespace reference)
- VehicleEffects — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:32Z | runtime_introspection | Read-only REPL inventory: 122 symbols and 117 relationships.
