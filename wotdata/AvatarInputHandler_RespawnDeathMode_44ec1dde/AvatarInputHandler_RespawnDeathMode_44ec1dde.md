# AvatarInputHandler.RespawnDeathMode runtime API

- Module: AvatarInputHandler.RespawnDeathMode
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:40Z
- Symbols: 158
- Resources: 0

## Runtime symbols

### AvatarInputHandler.RespawnDeathMode

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ArcadeCamera", 
    "BattleReplay", 
    "BigWorld", 
    "GUI", 
    "IBattleSessionProvider", 
    "IControlMode", 
    "RespawnDeathMode", 
    "SoundGroups", 
    "absolute_import", 
    "aih_global_binding", 
    "clamp", 
    "dependency", 
    "weakref"
  ]
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
  "attribute_names": [
    "REASONS_AFFECT_CAMERA_DIRECTLY", 
    "_ArcadeCamera__adjustMinDistForShotPointCalc", 
    "_ArcadeCamera__applyNoiseImpulse", 
    "_ArcadeCamera__calcAimMatrix", 
    "_ArcadeCamera__calcAimOffset", 
    "_ArcadeCamera__calcCurOscillatorAcceleration", 
    "_ArcadeCamera__calcFocalPoint", 
    "_ArcadeCamera__calcRelativeDist", 
    "_ArcadeCamera__calculateInputInertiaMinMax", 
    "_ArcadeCamera__changeZoomState", 
    "_ArcadeCamera__checkNewDistance", 
    "_ArcadeCamera__compareCurrStateSettingsKey", 
    "_ArcadeCamera__getAbsoluteDistRange", 
    "_ArcadeCamera__getVehicleMProv", 
    "_ArcadeCamera__hideCommanderCamHint", 
    "_ArcadeCamera__isSettingsEnabled", 
    "_ArcadeCamera__keepCameraOrientation", 
    "_ArcadeCamera__onRecreateDevice", 
    "_ArcadeCamera__setCamera", 
    "_ArcadeCamera__setCameraAimPoint", 
    "_ArcadeCamera__setCameraPosition", 
    "_ArcadeCamera__setVehicleMProv", 
    "_ArcadeCamera__settingsCache", 
    "_ArcadeCamera__setupCameraProviders", 
    "_ArcadeCamera__setupCameraTransition", 
    "_ArcadeCamera__startInputInertiaTransition", 
    "_ArcadeCamera__update", 
    "_ArcadeCamera__updateAdvancedCollision", 
    "_ArcadeCamera__updateAngles", 
    "_ArcadeCamera__updateCollideAnimator", 
    "_ArcadeCamera__updateLodBiasForTanks", 
    "_ArcadeCamera__updateOscillators", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_FOCAL_POINT_CHANGE_SPEED", 
    "_FOCAL_POINT_MIN_DIFF", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_aimOffset", 
    "_cameraUpdate", 
    "_createCamera", 
    "_getConfigsKey", 
    "_getFovRatio", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_setDynamicCollisions", 
    "_updateCameraSettings", 
    "_updateProperties", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "angles", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "cloneState", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "focusOnPos", 
    "getCameraDistance", 
    "getPivotSettings", 
    "getReasonsAffectCameraDirectly", 
    "getTargetMProv", 
    "handleKeyEvent", 
    "inputInertiaTeleport", 
    "isCamInTransition", 
    "isCameraDynamic", 
    "isInArcadeZoomState", 
    "reinitMatrix", 
    "reload", 
    "restartCameraTransition", 
    "setCameraDistance", 
    "setPivotSettings", 
    "setToVehicleDirection", 
    "setUserConfigValue", 
    "setYawPitch", 
    "shiftCamPos", 
    "update", 
    "vehicleMProv", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimOffset

- Kind: method
- Signature: (self, oscillationsZoomMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Kind: method
- Signature: (self, shotPoint, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__changeZoomState

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__checkNewDistance

- Kind: method
- Signature: (self, newDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Kind: method
- Signature: (self, settingsKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraPosition

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAngles

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getFovRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._setDynamicCollisions

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.angles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.cloneState

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.focusOnPos

- Kind: method
- Signature: (self, preferredPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getPivotSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getTargetMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.inputInertiaTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCamInTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isInArcadeZoomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reinitMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.restartCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setPivotSettings

- Kind: method
- Signature: (self, heightAboveBase, focusRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setToVehicleDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setYawPitch

- Kind: method
- Signature: (self, yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.shiftCamPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.ArcadeCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.ArcadeCamera"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "alwaysReceiveKeyEvents", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableSwitchAutorotationMode", 
    "getAimingMode", 
    "getDesiredShotPoint", 
    "getPreferredAutorotationMode", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "isManualBind", 
    "isSelfVehicle", 
    "onAutorotationChanged", 
    "onMinimapClicked", 
    "onRecreateDevice", 
    "onSwitchViewpoint", 
    "prerequisites", 
    "resetAimingMode", 
    "resetGunMarkers", 
    "selectPlayer", 
    "selectViewPoint", 
    "setAimingMode", 
    "setForcedGuiControlMode", 
    "setGUIVisible", 
    "setGunMarkerFlag", 
    "setObservedVehicle", 
    "updateGunMarker", 
    "updateShootingStatus", 
    "updateTargetedEnemiesForGuns", 
    "updateTrajectory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.alwaysReceiveKeyEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.enableSwitchAutorotationMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.getAimingMode

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.getPreferredAutorotationMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.isManualBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.isSelfVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onAutorotationChanged

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onMinimapClicked

- Kind: method
- Signature: (self, worldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.onSwitchViewpoint

- Kind: method
- Signature: (self, vehicleID, cameraPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.prerequisites

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.resetAimingMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.resetGunMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.selectPlayer

- Kind: method
- Signature: (self, vehID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.selectViewPoint

- Kind: method
- Signature: (self, pointID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setAimingMode

- Kind: method
- Signature: (self, enable, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setForcedGuiControlMode

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setGUIVisible

- Kind: method
- Signature: (self, isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setGunMarkerFlag

- Kind: method
- Signature: (self, positive, bit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.setObservedVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateGunMarker

- Kind: method
- Signature: (self, markerType, gunMarkerInfo, supportMarkersInfo, relaxTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateShootingStatus

- Kind: method
- Signature: (self, canShoot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateTargetedEnemiesForGuns

- Kind: method
- Signature: (self, collisions)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.IControlMode.updateTrajectory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.IControlMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_RespawnDeathMode__aimOffset", 
    "aimingMode", 
    "camera", 
    "create", 
    "curVehicleID", 
    "destroy", 
    "disable", 
    "enable", 
    "guiSessionProvider", 
    "handleMouseEvent", 
    "isEnabled"
  ], 
  "bases": [
    "AvatarInputHandler.control_modes.IControlMode"
  ]
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.aimingMode

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.curVehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.RespawnDeathMode.RespawnDeathMode"
}

### AvatarInputHandler.RespawnDeathMode.clamp

- Kind: function
- Signature: (minVal, maxVal, val)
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

- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.ArcadeCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.alwaysReceiveKeyEvents (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.enableSwitchAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.getAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.getPreferredAutorotationMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.isManualBind (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.isSelfVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onAutorotationChanged (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onMinimapClicked (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.onSwitchViewpoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.prerequisites (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.resetAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.resetGunMarkers (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.selectPlayer (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.selectViewPoint (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setAimingMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setForcedGuiControlMode (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setGUIVisible (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setGunMarkerFlag (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.setObservedVehicle (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateGunMarker (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateShootingStatus (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateTargetedEnemiesForGuns (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.IControlMode.updateTrajectory (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.IControlMode — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.create (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.destroy (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.disable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.enable (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_METHOD → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.aimingMode (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.camera (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.curVehicleID (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — DECLARES_PROPERTY → AvatarInputHandler.RespawnDeathMode.RespawnDeathMode.isEnabled (Runtime property descriptor)
- AvatarInputHandler.RespawnDeathMode.RespawnDeathMode — INHERITS → AvatarInputHandler.control_modes.IControlMode (Runtime class __bases__)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → SoundGroups (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.RespawnDeathMode — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:40Z | runtime_introspection | Read-only REPL inventory: 158 symbols and 165 relationships.
