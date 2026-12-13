# AvatarInputHandler.PostmortemDelay runtime API

- Module: AvatarInputHandler.PostmortemDelay
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:24Z
- Symbols: 99
- Resources: 0

## Runtime symbols

### AvatarInputHandler.PostmortemDelay

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "ArcadeCamera", 
    "BigWorld", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "Math", 
    "PostmortemDelay", 
    "absolute_import", 
    "g_playerEvents", 
    "math", 
    "math_utils"
  ]
}

### AvatarInputHandler.PostmortemDelay.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera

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

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimOffset

- Kind: method
- Signature: (self, oscillationsZoomMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Kind: method
- Signature: (self, shotPoint, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__changeZoomState

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__checkNewDistance

- Kind: method
- Signature: (self, newDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Kind: method
- Signature: (self, settingsKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraPosition

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAngles

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._getFovRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._setDynamicCollisions

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.angles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.cloneState

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.focusOnPos

- Kind: method
- Signature: (self, preferredPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getPivotSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.getTargetMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.inputInertiaTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCamInTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.isInArcadeZoomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.reinitMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.restartCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setPivotSettings

- Kind: method
- Signature: (self, heightAboveBase, focusRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setToVehicleDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.setYawPitch

- Kind: method
- Signature: (self, yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.shiftCamPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.ArcadeCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.ArcadeCamera"
}

### AvatarInputHandler.PostmortemDelay.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.PostmortemDelay.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "FADE_DELAY_TIME", 
    "KILLER_VEHICLE_CAMERA_DISTANCE", 
    "KILLER_VEHICLE_CAMERA_PIVOT_SETTINGS", 
    "KILLER_VEHICLE_PITCH_OFFSET", 
    "KILLER_VISION_TIME", 
    "_PostmortemDelay__cancelWait", 
    "_PostmortemDelay__fadeScreen", 
    "_PostmortemDelay__moveCameraTo", 
    "_PostmortemDelay__onContinueBattle", 
    "_PostmortemDelay__onKillerVisionFinished", 
    "_PostmortemDelay__onRoundFinished", 
    "_PostmortemDelay__onVehicleLeaveWorld", 
    "_PostmortemDelay__setCameraSettings", 
    "_PostmortemDelay__showChoiceWindow", 
    "_PostmortemDelay__startKillerVision", 
    "_PostmortemDelay__tryStartKillerVision", 
    "destroy", 
    "handleMouseEvent", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__cancelWait

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__fadeScreen

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__moveCameraTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onContinueBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onKillerVisionFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onRoundFinished

- Kind: method
- Signature: (self, period, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__setCameraSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__showChoiceWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__startKillerVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__tryStartKillerVision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.PostmortemDelay.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.PostmortemDelay.PostmortemDelay"
}

### AvatarInputHandler.PostmortemDelay.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.PostmortemDelay.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.PostmortemDelay.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.PostmortemDelay.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.PostmortemDelay.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.PostmortemDelay.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay.ArcadeCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__cancelWait (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__fadeScreen (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__moveCameraTo (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onContinueBattle (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onKillerVisionFinished (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onRoundFinished (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__onVehicleLeaveWorld (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__setCameraSettings (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__showChoiceWindow (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__startKillerVision (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay._PostmortemDelay__tryStartKillerVision (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay.destroy (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay.start (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — DECLARES_METHOD → AvatarInputHandler.PostmortemDelay.PostmortemDelay.stop (Runtime class dictionary)
- AvatarInputHandler.PostmortemDelay.PostmortemDelay — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.PostmortemDelay — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- AvatarInputHandler.PostmortemDelay — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.PostmortemDelay — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.PostmortemDelay — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.PostmortemDelay — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:40Z | runtime_introspection | Read-only REPL inventory: 99 symbols and 101 relationships.
