# grinch.avatar_input_handler.grinch_map_case_mode runtime API

- Module: grinch.avatar_input_handler.grinch_map_case_mode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:27Z
- Symbols: 113
- Resources: 0

## Runtime symbols

### grinch.avatar_input_handler.grinch_map_case_mode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "AimingSystems", 
    "ArcadeCamera", 
    "BigWorld", 
    "CTRL_MODE_NAME", 
    "CollisionFlags", 
    "CommandMapping", 
    "GrinchArcadeMapCaseControlMode", 
    "GrinchMissileReticle", 
    "GrinchTurretStrikeSelector", 
    "List", 
    "MISSILE_ABILITY_EQUIPMENT_ID", 
    "MapCaseMode", 
    "NULL_ENTITY_ID", 
    "SWITCHING_AREA_PERCENTAGE", 
    "TRACKING_COMPONENT_NAME", 
    "TURRET_MINIMUM_ROTATION", 
    "TURRET_SPHERE_COLLIDER_RADIUS", 
    "TYPE_CHECKING", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "Y_CENTER_OFFSET_PERCENTAGE", 
    "_DIR_UP", 
    "_MissilesStrikeSelector", 
    "_SQRT_2", 
    "absolute_import", 
    "cameras", 
    "division", 
    "getPointOnScreen", 
    "getVisibilityCheckPointsGen", 
    "isPointOnScreen", 
    "isVehicleVisible", 
    "isVehicleVisibleFromPlayersTurret", 
    "math"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode.CollisionFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "TRIANGLE_BLENDED", 
    "TRIANGLE_CAMERANOCOLLIDE", 
    "TRIANGLE_COLLISIONFLAG_MASK", 
    "TRIANGLE_DOUBLESIDED", 
    "TRIANGLE_MATERIALKIND_MASK", 
    "TRIANGLE_MATERIALKIND_SHIFT", 
    "TRIANGLE_NOCOLLIDE", 
    "TRIANGLE_NOT_IN_BSP", 
    "TRIANGLE_PROJECTILENOCOLLIDE", 
    "TRIANGLE_TERRAIN", 
    "TRIANGLE_TRANSPARENT", 
    "TRIANGLE_WATER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MODE_NAME", 
    "SNIPER_MODE", 
    "_createCamera", 
    "_getCameraDesiredShotPoint", 
    "_getPreferedPositionOnQuit", 
    "_initCamera", 
    "destroy", 
    "disable", 
    "enable", 
    "handleKeyEvent"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode.MapCaseControlModeBase"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._createCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getCameraDesiredShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getPreferedPositionOnQuit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._initCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getPointDistanceFromOffsetCenter", 
    "_intersected", 
    "_isTargetInFrontOfTurret", 
    "_isTurretInCorrectRotation", 
    "_pickTarget", 
    "_validateVehicle", 
    "processSelection"
  ], 
  "bases": [
    "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._getPointDistanceFromOffsetCenter

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTargetInFrontOfTurret

- Kind: method
- Signature: (self, position, turretVisionAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTurretInCorrectRotation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._pickTarget

- Kind: method
- Signature: (self, vehicleList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._validateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_isTerrain", 
    "_validatePosition"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._isTerrain

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector"
}

### grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._validatePosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector"
}

### grinch.avatar_input_handler.grinch_map_case_mode.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode.MISSILE_ABILITY_EQUIPMENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.avatar_input_handler.grinch_map_case_mode.NULL_ENTITY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.avatar_input_handler.grinch_map_case_mode.SWITCHING_AREA_PERCENTAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch.avatar_input_handler.grinch_map_case_mode.TRACKING_COMPONENT_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### grinch.avatar_input_handler.grinch_map_case_mode.TURRET_MINIMUM_ROTATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch.avatar_input_handler.grinch_map_case_mode.TURRET_SPHERE_COLLIDER_RADIUS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.avatar_input_handler.grinch_map_case_mode.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2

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

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector2"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3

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

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector3"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4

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

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode.Vector4"
}

### grinch.avatar_input_handler.grinch_map_case_mode.Y_CENTER_OFFSET_PERCENTAGE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_intersected", 
    "destroy", 
    "processSelection", 
    "tick"
  ], 
  "bases": [
    "AvatarInputHandler.MapCaseMode._DefaultStrikeSelector", 
    "AvatarInputHandler.MapCaseMode._VehiclesSelector"
  ]
}

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector._intersected

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.processSelection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

### grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector"
}

### grinch.avatar_input_handler.grinch_map_case_mode._SQRT_2

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### grinch.avatar_input_handler.grinch_map_case_mode.getPointOnScreen

- Kind: function
- Signature: (point)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.avatar_input_handler.grinch_map_case_mode.getVisibilityCheckPointsGen

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.avatar_input_handler.grinch_map_case_mode.isPointOnScreen

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.avatar_input_handler.grinch_map_case_mode.isVehicleVisible

- Kind: function
- Signature: (vehicle, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### grinch.avatar_input_handler.grinch_map_case_mode.isVehicleVisibleFromPlayersTurret

- Kind: function
- Signature: (vehicle)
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

- grinch.avatar_input_handler.grinch_map_case_mode.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.CollisionFlags — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._createCamera (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getCameraDesiredShotPoint (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._getPreferedPositionOnQuit (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode._initCamera (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.destroy (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.disable (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.enable (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode.handleKeyEvent (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchArcadeMapCaseControlMode — INHERITS → AvatarInputHandler.MapCaseMode.MapCaseControlModeBase (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._getPointDistanceFromOffsetCenter (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._intersected (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTargetInFrontOfTurret (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._isTurretInCorrectRotation (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._pickTarget (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle._validateVehicle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle.processSelection (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchMissileReticle — INHERITS → grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._isTerrain (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector._validatePosition (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.GrinchTurretStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._ArcadeBomberStrikeSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.List — INHERITS → __builtin__.list (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.angle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.cross2D (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.distTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.dot (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.flatDistTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.getVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.list (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.normalise (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.scale (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.set (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setPitchYaw (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.setVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.signedAngle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.tuple (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.isReference (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.length (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.lengthSquared (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.x (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector2.y (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.angle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.cross2D (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.distTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.dot (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.flatDistTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.getVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isZero (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.list (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.normalise (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.scale (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.set (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setPitchYaw (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.setVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.signedAngle (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.tuple (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.isReference (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.length (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.lengthSquared (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.pitch (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.x (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.y (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.yaw (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector3.z (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.cross2D (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.distTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.dot (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistSqrTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.flatDistTo (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.getVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.list (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.normalise (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.scale (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.set (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setPitchYaw (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.setVector (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.tuple (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.isReference (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.length (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.lengthSquared (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.w (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.x (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.y (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — DECLARES_PROPERTY → grinch.avatar_input_handler.grinch_map_case_mode.Vector4.z (Runtime property descriptor)
- grinch.avatar_input_handler.grinch_map_case_mode.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector._intersected (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.destroy (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.processSelection (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector — DECLARES_METHOD → grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector.tick (Runtime class dictionary)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._DefaultStrikeSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode._MissilesStrikeSelector — INHERITS → AvatarInputHandler.MapCaseMode._VehiclesSelector (Runtime class __bases__)
- grinch.avatar_input_handler.grinch_map_case_mode — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode — IMPORTS → AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode — IMPORTS → AvatarInputHandler.MapCaseMode (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode — IMPORTS → CommandMapping (Runtime module namespace reference)
- grinch.avatar_input_handler.grinch_map_case_mode — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:52Z | runtime_introspection | Read-only REPL inventory: 113 symbols and 107 relationships.
- 2026-12-13T12:18:27Z | runtime_introspection | Read-only REPL inventory: 113 symbols and 107 relationships.
