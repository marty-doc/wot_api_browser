# AvatarInputHandler.AimingSystems runtime API

- Module: AvatarInputHandler.AimingSystems
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:17Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### AvatarInputHandler.AimingSystems

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "BigWorld", 
    "CollisionStrategy", 
    "EntityCollisionData", 
    "IAimingSystem", 
    "Math", 
    "MatrixProviders", 
    "SHOT_POINT_PLANAR_DEFAULT_MIN_DISTANCE", 
    "SPG_MINIMAL_AIMING_RADIUS", 
    "SPG_MINIMAL_AIMING_RADIUS_SQ", 
    "ShadowEffect", 
    "TankPartNames", 
    "Vector3", 
    "_getDesiredShotPointUncached", 
    "_logger", 
    "_trackcalls", 
    "absolute_import", 
    "collideDynamicAndStatic", 
    "collideVehiclesAndStaticScene", 
    "disableShotPointCache", 
    "g_desiredShotPoint", 
    "g_frameStamp", 
    "getCappedShotTargetInfos", 
    "getCenteredPlayerGunMat", 
    "getDesiredShotPoint", 
    "getGunJointMat", 
    "getGunMatrixProvider", 
    "getPlayerGunMat", 
    "getPlayerTurretMats", 
    "getShotTargetInfo", 
    "getTurretJointMat", 
    "getTurretJointOffset", 
    "getTurretMatrixProvider", 
    "getTurretYawGunPitch", 
    "logging", 
    "magnetic_aim", 
    "math", 
    "math_utils", 
    "shootInSkyPoint", 
    "shootInSkyPointHelper", 
    "wraps"
  ]
}

### AvatarInputHandler.AimingSystems.CollisionStrategy

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "COLLIDE_DYNAMIC_AND_STATIC", 
    "COLLIDE_VEHICLES_AND_STATIC_SCENE", 
    "getCollisionFunction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.AimingSystems.CollisionStrategy.getCollisionFunction

- Kind: method
- Signature: (cls, collisionStrategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.CollisionStrategy"
}

### AvatarInputHandler.AimingSystems.EntityCollisionData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EntityCollisionData__isVehicle", 
    "armor", 
    "entity", 
    "hitAngleCos", 
    "isVehicle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.AimingSystems.EntityCollisionData.isVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.EntityCollisionData"
}

### AvatarInputHandler.AimingSystems.IAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "aimMatrix", 
    "destroy", 
    "disable", 
    "enable", 
    "getDesiredShotPoint", 
    "getShotPoint", 
    "getZoom", 
    "handleMovement", 
    "matrix", 
    "setAimingLimits", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.AimingSystems.IAimingSystem.aimMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.enable

- Kind: method
- Signature: (self, targetPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.getDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.getShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.getZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.handleMovement

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.matrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.setAimingLimits

- Kind: method
- Signature: (self, distances)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.IAimingSystem.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.IAimingSystem"
}

### AvatarInputHandler.AimingSystems.MatrixProviders

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "product"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.AimingSystems.MatrixProviders.product

- Kind: method
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.MatrixProviders"
}

### AvatarInputHandler.AimingSystems.SHOT_POINT_PLANAR_DEFAULT_MIN_DISTANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.AimingSystems.SPG_MINIMAL_AIMING_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.AimingSystems.SPG_MINIMAL_AIMING_RADIUS_SQ

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.AimingSystems.TankPartNames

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

### AvatarInputHandler.AimingSystems.TankPartNames.getActualNodeNameByPartName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.TankPartNames"
}

### AvatarInputHandler.AimingSystems.TankPartNames.getIdx

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.TankPartNames"
}

### AvatarInputHandler.AimingSystems.Vector3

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

### AvatarInputHandler.AimingSystems.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.AimingSystems.Vector3"
}

### AvatarInputHandler.AimingSystems._getDesiredShotPointUncached

- Kind: function
- Signature: (start, direction, onlyOnGround, isStrategicMode, terrainOnlyCheck, shotDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### AvatarInputHandler.AimingSystems._trackcalls

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.collideDynamicAndStatic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.collideVehiclesAndStaticScene

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.disableShotPointCache

- Kind: function
- Signature: (f)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.g_frameStamp

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.AimingSystems.getCappedShotTargetInfos

- Kind: function
- Signature: (shotPos, shotVec, gravity, shotDescr, vehicleID, minBounds, maxBounds, collisionStrategy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getCenteredPlayerGunMat

- Kind: function
- Signature: (turretYaw=0.0, gunPitch=0.0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getDesiredShotPoint

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getGunJointMat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getGunMatrixProvider

- Kind: function
- Signature: (vehicleTypeDescriptor, turretMatrixProvider, gunPitchMatrixProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getPlayerGunMat

- Kind: function
- Signature: (turretYaw=0.0, gunPitch=0.0, overrideTurretLocalZ=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getPlayerTurretMats

- Kind: function
- Signature: (turretYaw=0.0, gunPitch=0.0, overrideTurretLocalZ=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getShotTargetInfo

- Kind: function
- Signature: (vehicle, preferredTargetPoint, gunRotator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getTurretJointMat

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getTurretJointOffset

- Kind: function
- Signature: (vehicleTypeDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getTurretMatrixProvider

- Kind: function
- Signature: (vehicleTypeDescriptor, vehicleMatrixProvider, turretYawMatrixProvider)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.getTurretYawGunPitch

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.shootInSkyPoint

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.shootInSkyPointHelper

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.AimingSystems.wraps

- Kind: function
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

- AvatarInputHandler.AimingSystems.CollisionStrategy — DECLARES_METHOD → AvatarInputHandler.AimingSystems.CollisionStrategy.getCollisionFunction (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.CollisionStrategy — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.EntityCollisionData — DECLARES_METHOD → AvatarInputHandler.AimingSystems.EntityCollisionData.isVehicle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.EntityCollisionData — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_METHOD → AvatarInputHandler.AimingSystems.IAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.IAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.IAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.IAimingSystem.matrix (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.IAimingSystem — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.MatrixProviders — DECLARES_METHOD → AvatarInputHandler.AimingSystems.MatrixProviders.product (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.MatrixProviders — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.TankPartNames — DECLARES_METHOD → AvatarInputHandler.AimingSystems.TankPartNames.getActualNodeNameByPartName (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.TankPartNames — DECLARES_METHOD → AvatarInputHandler.AimingSystems.TankPartNames.getIdx (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.TankPartNames — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_METHOD → AvatarInputHandler.AimingSystems.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.AimingSystems.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.AimingSystems.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.AimingSystems — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.AimingSystems — IMPORTS → AvatarInputHandler.AimingSystems.ShadowEffect (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems — IMPORTS → AvatarInputHandler.AimingSystems.magnetic_aim (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.AimingSystems — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:35Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 55 relationships.
- 2026-12-13T12:14:17Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 55 relationships.
