# gui.simple_turret_rotator runtime API

- Module: gui.simple_turret_rotator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:03Z
- Symbols: 85
- Resources: 0

## Runtime symbols

### gui.simple_turret_rotator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "BigWorld", 
    "Event", 
    "Math", 
    "MatrixAnimator", 
    "SimpleTurretRotator", 
    "TankNodeNames", 
    "VehicleGunRotator", 
    "absolute_import", 
    "logger", 
    "logging", 
    "math_utils"
  ]
}

### gui.simple_turret_rotator.MatrixAnimator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "matrix", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.simple_turret_rotator.MatrixAnimator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.MatrixAnimator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 827, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.MatrixAnimator.matrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.MatrixAnimator"
}

### gui.simple_turret_rotator.MatrixAnimator.update

- Kind: method
- Signature: (self, matrix, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.MatrixAnimator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "matrix", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 833, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_SimpleTurretRotator__ROTATION_TICK_LENGTH", 
    "_SimpleTurretRotator__easing", 
    "_SimpleTurretRotator__easingCls", 
    "_SimpleTurretRotator__isStarted", 
    "_SimpleTurretRotator__onTick", 
    "_SimpleTurretRotator__rotationTime", 
    "_SimpleTurretRotator__targetTurretYaw", 
    "_SimpleTurretRotator__timerID", 
    "_SimpleTurretRotator__turretMatrixAnimator", 
    "_SimpleTurretRotator__turretPitch", 
    "_SimpleTurretRotator__turretTranslation", 
    "_SimpleTurretRotator__turretYaw", 
    "_SimpleTurretRotator__updateTurretMatrix", 
    "_eventsManager", 
    "destroy", 
    "isStarted", 
    "onTurretRotated", 
    "onTurretRotationStarted", 
    "reset", 
    "setEasing", 
    "start", 
    "stop", 
    "turretMatrix", 
    "turretYaw"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.simple_turret_rotator.SimpleTurretRotator._SimpleTurretRotator__onTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 117, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator._SimpleTurretRotator__updateTurretMatrix

- Kind: method
- Signature: (self, yaw, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "yaw", 
      "time"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator"
}

### gui.simple_turret_rotator.SimpleTurretRotator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator.setEasing

- Kind: method
- Signature: (self, easingCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "easingCls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 89, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator.start

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetTurretYaw", 
      "rotationTime"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/simple_turret_rotator.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.SimpleTurretRotator.turretMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator"
}

### gui.simple_turret_rotator.SimpleTurretRotator.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.SimpleTurretRotator"
}

### gui.simple_turret_rotator.TankNodeNames

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CHASSIS_MID_TRAIL", 
    "GUI", 
    "GUN_FIRE", 
    "GUN_INCLINATION", 
    "GUN_JOINT", 
    "GUN_RECOIL", 
    "GUN_RECOIL_L", 
    "GUN_RECOIL_R", 
    "HULL_FIRE_1", 
    "HULL_SWINGING", 
    "TRACK_LEFT_FRONT", 
    "TRACK_LEFT_MID", 
    "TRACK_LEFT_REAR", 
    "TRACK_LEFT_UP_FRONT", 
    "TRACK_LEFT_UP_REAR", 
    "TRACK_RIGHT_FRONT", 
    "TRACK_RIGHT_MID", 
    "TRACK_RIGHT_REAR", 
    "TRACK_RIGHT_UP_FRONT", 
    "TRACK_RIGHT_UP_REAR", 
    "TURRET_JOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.simple_turret_rotator.VehicleGunRotator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 77, 
  "attribute_names": [
    "ANGLE_EPS", 
    "USE_LOCK_PREDICTION", 
    "_VehicleGunRotator__AIMING_PERFECTION_DELAY", 
    "_VehicleGunRotator__AIMING_PERFECTION_RANGE", 
    "_VehicleGunRotator__INSUFFICIENT_TIME_DIFF", 
    "_VehicleGunRotator__MAX_TIME_DIFF", 
    "_VehicleGunRotator__ROTATION_TICK_LENGTH", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_CONST", 
    "_VehicleGunRotator__TURRET_YAW_ALLOWED_ERROR_FACTOR", 
    "_VehicleGunRotator__applyTurretYawLimits", 
    "_VehicleGunRotator__calcAngleBetweenShotPointAndMarker", 
    "_VehicleGunRotator__getCappedShotTargetInfo", 
    "_VehicleGunRotator__getGunInstallationShotsInfo", 
    "_VehicleGunRotator__getGunMarkerInfo", 
    "_VehicleGunRotator__getGunPitchLimits", 
    "_VehicleGunRotator__getGunStaticPitch", 
    "_VehicleGunRotator__getRotationWays", 
    "_VehicleGunRotator__getShotPosition", 
    "_VehicleGunRotator__getSupportMarkersInfo", 
    "_VehicleGunRotator__getTargetedEnemyForGun", 
    "_VehicleGunRotator__getTimeDiff", 
    "_VehicleGunRotator__getTurretStaticYaw", 
    "_VehicleGunRotator__getTurretYawLimits", 
    "_VehicleGunRotator__getTurretYawWithSpeedLimit", 
    "_VehicleGunRotator__isOutOfLimits", 
    "_VehicleGunRotator__onTick", 
    "_VehicleGunRotator__onVehicleFeedbackReceived", 
    "_VehicleGunRotator__rotate", 
    "_VehicleGunRotator__sessionProvider", 
    "_VehicleGunRotator__set_clientMode", 
    "_VehicleGunRotator__set_shotPointSourceFunctor", 
    "_VehicleGunRotator__set_showServerMarker", 
    "_VehicleGunRotator__set_targetLastShotPoint", 
    "_VehicleGunRotator__shotPointSourceFunctor_Default", 
    "_VehicleGunRotator__stopTrackingWithPerfection", 
    "_VehicleGunRotator__syncWithServerTurretYaw", 
    "_VehicleGunRotator__trackPointOnServer", 
    "_VehicleGunRotator__updateGunMarker", 
    "_VehicleGunRotator__updateGunMatrix", 
    "_VehicleGunRotator__updateShotPointOnServer", 
    "_VehicleGunRotator__updateTurretMatrix", 
    "applySettings", 
    "clientMode", 
    "destroy", 
    "dispersionAngle", 
    "fixShotPosition", 
    "forceGunParams", 
    "getAttachedVehicleID", 
    "getAvatarOwnVehicleStabilisedMatrix", 
    "getCurShotDispersionAngles", 
    "getCurShotPosition", 
    "getNextGunPitch", 
    "getNextTurretYaw", 
    "getShotParams", 
    "gunMatrix", 
    "gunPitch", 
    "lock", 
    "markerInfo", 
    "maxturretRotationSpeed", 
    "predictLockedTargetShotPoint", 
    "reset", 
    "setShotPosition", 
    "settingsCore", 
    "shotPointSourceFunctor", 
    "showServerMarker", 
    "start", 
    "stop", 
    "stopTrackingOnServer", 
    "switchActiveGun", 
    "targetLastShotPoint", 
    "turretMatrix", 
    "turretRotationSpeed", 
    "turretYaw", 
    "unFixShotPosition", 
    "update", 
    "updateMultiGunCollisionData", 
    "updateRotationAndGunMarker"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits

- Kind: method
- Signature: (self, diff, angle, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "diff", 
      "angle", 
      "limits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 554, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo

- Kind: method
- Signature: (self, shotPos, shotVec, shotDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shotPos", 
      "shotVec", 
      "shotDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 704, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gunInstallationIndex"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo

- Kind: method
- Signature: (self, shotPos, shotVec, dispersionAngles, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "shotPos", 
      "shotVec", 
      "dispersionAngles", 
      "gunIndex"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getRotationWays

- Kind: method
- Signature: (self, curAngle, shotAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "curAngle", 
      "shotAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 529, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getShotPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "turretYaw", 
      "gunPitch", 
      "gunOffset", 
      "shotDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 609, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 659, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun

- Kind: method
- Signature: (self, gunShotPosition, excludeTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "gunShotPosition", 
      "excludeTeam"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 678, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 358, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 795, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit

- Kind: method
- Signature: (self, angle, diff, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "angle", 
      "diff", 
      "limit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 569, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits

- Kind: method
- Signature: (self, angle, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "angle", 
      "limits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 539, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__onTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "eventID", 
      "vehicleID", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 768, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__rotate

- Kind: method
- Signature: (self, shotPoint, timeDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotPoint", 
      "timeDiff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_clientMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 311, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 394, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw

- Kind: method
- Signature: (self, turretYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "turretYaw"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 514, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer

- Kind: method
- Signature: (self, shotPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "forceRelaxTime"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 465, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix

- Kind: method
- Signature: (self, pitch, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "pitch", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer

- Kind: method
- Signature: (self, shotPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "shotPoint"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 406, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix

- Kind: method
- Signature: (self, yaw, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "yaw", 
      "time"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 708, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.clientMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.dispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.fixShotPosition

- Kind: method
- Signature: (self, turretYaw, gunPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "turretYaw", 
      "gunPitch"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.forceGunParams

- Kind: method
- Signature: (self, turretYaw, gunPitch, dispAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "turretYaw", 
      "gunPitch", 
      "dispAngle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.getAttachedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 626, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 742, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.getCurShotDispersionAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.getCurShotPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.getNextGunPitch

- Kind: method
- Signature: (self, curAngle, shotAngle, timeDiff, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "curAngle", 
      "shotAngle", 
      "timeDiff", 
      "angleLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.getNextTurretYaw

- Kind: method
- Signature: (self, curAngle, shotAngle, speedLimit, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "curAngle", 
      "shotAngle", 
      "speedLimit", 
      "angleLimits"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.getShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "targetPoint", 
      "ignoreYawLimits", 
      "overrideShotDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.gunMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.lock

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isLocked"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.markerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.maxturretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.predictLockedTargetShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.setShotPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "shotPos", 
      "shotVec", 
      "dispersionAngle", 
      "forceValueRefresh"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 197, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.shotPointSourceFunctor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.showServerMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.stopTrackingOnServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.switchActiveGun

- Kind: method
- Signature: (self, activeGuns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "activeGuns"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.targetLastShotPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.turretMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.turretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator"
}

### gui.simple_turret_rotator.VehicleGunRotator.unFixShotPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.update

- Kind: method
- Signature: (self, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "turretYaw", 
      "gunPitch", 
      "maxTurretRotationSpeed", 
      "maxGunRotationSpeed"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 166, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.updateMultiGunCollisionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.VehicleGunRotator.updateRotationAndGunMarker

- Kind: method
- Signature: (self, shotPoint, timeDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.simple_turret_rotator.VehicleGunRotator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "shotPoint", 
      "timeDiff"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "D:/Denis/World_of_Tanks_EU/res_mods/2.4.1.1/scripts/client/VehicleGunRotator.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.simple_turret_rotator.logger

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.simple_turret_rotator.MatrixAnimator — DECLARES_METHOD → gui.simple_turret_rotator.MatrixAnimator.destroy (Runtime class dictionary)
- gui.simple_turret_rotator.MatrixAnimator — DECLARES_METHOD → gui.simple_turret_rotator.MatrixAnimator.update (Runtime class dictionary)
- gui.simple_turret_rotator.MatrixAnimator — DECLARES_PROPERTY → gui.simple_turret_rotator.MatrixAnimator.matrix (Runtime property descriptor)
- gui.simple_turret_rotator.MatrixAnimator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_METHOD → gui.simple_turret_rotator.SimpleTurretRotator._SimpleTurretRotator__onTick (Runtime class dictionary)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_METHOD → gui.simple_turret_rotator.SimpleTurretRotator._SimpleTurretRotator__updateTurretMatrix (Runtime class dictionary)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_METHOD → gui.simple_turret_rotator.SimpleTurretRotator.destroy (Runtime class dictionary)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_METHOD → gui.simple_turret_rotator.SimpleTurretRotator.reset (Runtime class dictionary)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_METHOD → gui.simple_turret_rotator.SimpleTurretRotator.setEasing (Runtime class dictionary)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_METHOD → gui.simple_turret_rotator.SimpleTurretRotator.start (Runtime class dictionary)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_METHOD → gui.simple_turret_rotator.SimpleTurretRotator.stop (Runtime class dictionary)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.SimpleTurretRotator.isStarted (Runtime property descriptor)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.SimpleTurretRotator.turretMatrix (Runtime property descriptor)
- gui.simple_turret_rotator.SimpleTurretRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.SimpleTurretRotator.turretYaw (Runtime property descriptor)
- gui.simple_turret_rotator.SimpleTurretRotator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.simple_turret_rotator.TankNodeNames — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getRotationWays (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getShotPosition (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__onTick (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__rotate (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_clientMode (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.applySettings (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.destroy (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.fixShotPosition (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.forceGunParams (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.getAttachedVehicleID (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.getCurShotDispersionAngles (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.getCurShotPosition (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.getNextGunPitch (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.getNextTurretYaw (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.getShotParams (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.lock (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.predictLockedTargetShotPoint (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.reset (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.setShotPosition (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.start (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.stop (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.stopTrackingOnServer (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.switchActiveGun (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.unFixShotPosition (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.update (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.updateMultiGunCollisionData (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_METHOD → gui.simple_turret_rotator.VehicleGunRotator.updateRotationAndGunMarker (Runtime class dictionary)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.clientMode (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.dispersionAngle (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.gunMatrix (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.gunPitch (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.markerInfo (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.maxturretRotationSpeed (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.shotPointSourceFunctor (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.showServerMarker (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.targetLastShotPoint (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.turretMatrix (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.turretRotationSpeed (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — DECLARES_PROPERTY → gui.simple_turret_rotator.VehicleGunRotator.turretYaw (Runtime property descriptor)
- gui.simple_turret_rotator.VehicleGunRotator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.simple_turret_rotator — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.simple_turret_rotator — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.simple_turret_rotator — IMPORTS → Event (Runtime module namespace reference)
- gui.simple_turret_rotator — IMPORTS → Math (Runtime module namespace reference)
- gui.simple_turret_rotator — IMPORTS → logging (Runtime module namespace reference)
- gui.simple_turret_rotator — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:03Z | runtime_introspection | Read-only REPL inventory: 85 symbols and 89 relationships.
