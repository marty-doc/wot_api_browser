# VehicleObserverGunRotator runtime API

- Module: VehicleObserverGunRotator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:37:33Z
- Symbols: 77
- Resources: 0

## Runtime symbols

### VehicleObserverGunRotator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BattleReplay", 
    "BigWorld", 
    "Math", 
    "VehicleGunRotator", 
    "VehicleObserverGunRotator", 
    "absolute_import"
  ]
}

### VehicleObserverGunRotator.VehicleGunRotator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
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

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits

- Kind: method
- Signature: (self, diff, angle, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo

- Kind: method
- Signature: (self, shotPos, shotVec, shotDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo

- Kind: method
- Signature: (self, gunInstallationIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo

- Kind: method
- Signature: (self, shotPos, shotVec, dispersionAngles, gunIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays

- Kind: method
- Signature: (self, curAngle, shotAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun

- Kind: method
- Signature: (self, gunShotPosition, excludeTeam)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit

- Kind: method
- Signature: (self, angle, diff, limit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits

- Kind: method
- Signature: (self, angle, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onTick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived

- Kind: method
- Signature: (self, eventID, vehicleID, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__rotate

- Kind: method
- Signature: (self, shotPoint, timeDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw

- Kind: method
- Signature: (self, turretYaw)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer

- Kind: method
- Signature: (self, shotPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix

- Kind: method
- Signature: (self, pitch, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer

- Kind: method
- Signature: (self, shotPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix

- Kind: method
- Signature: (self, yaw, time)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.clientMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.dispersionAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.fixShotPosition

- Kind: method
- Signature: (self, turretYaw, gunPitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.forceGunParams

- Kind: method
- Signature: (self, turretYaw, gunPitch, dispAngle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.getAttachedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.getCurShotDispersionAngles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.getCurShotPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.getNextGunPitch

- Kind: method
- Signature: (self, curAngle, shotAngle, timeDiff, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.getNextTurretYaw

- Kind: method
- Signature: (self, curAngle, shotAngle, speedLimit, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.getShotParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.gunMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.lock

- Kind: method
- Signature: (self, isLocked)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.markerInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.maxturretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.predictLockedTargetShotPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.setShotPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.shotPointSourceFunctor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.showServerMarker

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.stopTrackingOnServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.switchActiveGun

- Kind: method
- Signature: (self, activeGuns)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.targetLastShotPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.turretMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.turretRotationSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.unFixShotPosition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.update

- Kind: method
- Signature: (self, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.updateMultiGunCollisionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleGunRotator.updateRotationAndGunMarker

- Kind: method
- Signature: (self, shotPoint, timeDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "getAttachedVehicleID", 
    "getAvatarOwnVehicleStabilisedMatrix", 
    "getNextGunPitch", 
    "getNextTurretYaw", 
    "setShotPosition", 
    "start", 
    "update", 
    "updateRotationAndGunMarker"
  ], 
  "bases": [
    "VehicleGunRotator.VehicleGunRotator"
  ]
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.getAttachedVehicleID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.getAvatarOwnVehicleStabilisedMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.getNextGunPitch

- Kind: method
- Signature: (self, curAngle, shotAngle, timeDiff, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.getNextTurretYaw

- Kind: method
- Signature: (self, curAngle, shotAngle, speedLimit, angleLimits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.setShotPosition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.update

- Kind: method
- Signature: (self, turretYaw, gunPitch, maxTurretRotationSpeed, maxGunRotationSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

### VehicleObserverGunRotator.VehicleObserverGunRotator.updateRotationAndGunMarker

- Kind: method
- Signature: (self, shotPoint, timeDiff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "VehicleObserverGunRotator.VehicleObserverGunRotator"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__applyTurretYawLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__calcAngleBetweenShotPointAndMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getCappedShotTargetInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunInstallationShotsInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunMarkerInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunPitchLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getGunStaticPitch (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getRotationWays (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getSupportMarkersInfo (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTargetedEnemyForGun (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTimeDiff (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretStaticYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__getTurretYawWithSpeedLimit (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__isOutOfLimits (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onTick (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__onVehicleFeedbackReceived (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__rotate (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_clientMode (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_shotPointSourceFunctor (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_showServerMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__set_targetLastShotPoint (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__shotPointSourceFunctor_Default (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__stopTrackingWithPerfection (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__syncWithServerTurretYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__trackPointOnServer (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateGunMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateShotPointOnServer (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator._VehicleGunRotator__updateTurretMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.applySettings (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.destroy (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.fixShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.forceGunParams (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.getAttachedVehicleID (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.getAvatarOwnVehicleStabilisedMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.getCurShotDispersionAngles (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.getCurShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.getNextGunPitch (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.getNextTurretYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.getShotParams (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.lock (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.predictLockedTargetShotPoint (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.reset (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.setShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.start (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.stop (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.stopTrackingOnServer (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.switchActiveGun (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.unFixShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.update (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.updateMultiGunCollisionData (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleGunRotator.updateRotationAndGunMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.clientMode (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.dispersionAngle (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.gunMatrix (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.gunPitch (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.markerInfo (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.maxturretRotationSpeed (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.shotPointSourceFunctor (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.showServerMarker (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.targetLastShotPoint (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.turretMatrix (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.turretRotationSpeed (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — DECLARES_PROPERTY → VehicleObserverGunRotator.VehicleGunRotator.turretYaw (Runtime property descriptor)
- VehicleObserverGunRotator.VehicleGunRotator — INHERITS → __builtin__.object (Runtime class __bases__)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.getAttachedVehicleID (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.getAvatarOwnVehicleStabilisedMatrix (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.getNextGunPitch (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.getNextTurretYaw (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.setShotPosition (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.start (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.update (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — DECLARES_METHOD → VehicleObserverGunRotator.VehicleObserverGunRotator.updateRotationAndGunMarker (Runtime class dictionary)
- VehicleObserverGunRotator.VehicleObserverGunRotator — INHERITS → VehicleGunRotator.VehicleGunRotator (Runtime class __bases__)
- VehicleObserverGunRotator — IMPORTS → BattleReplay (Runtime module namespace reference)
- VehicleObserverGunRotator — IMPORTS → BigWorld (Runtime module namespace reference)
- VehicleObserverGunRotator — IMPORTS → Math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:37:33Z | runtime_introspection | Read-only REPL inventory: 77 symbols and 79 relationships.
