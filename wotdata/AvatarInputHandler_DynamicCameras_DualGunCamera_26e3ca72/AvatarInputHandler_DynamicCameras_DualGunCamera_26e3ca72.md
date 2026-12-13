# AvatarInputHandler.DynamicCameras.DualGunCamera runtime API

- Module: AvatarInputHandler.DynamicCameras.DualGunCamera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:20Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.DualGunCamera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "DualGunAimingSystem", 
    "DualGunAimingSystemRemote", 
    "DualGunCamera", 
    "SniperCamera", 
    "absolute_import", 
    "getCameraAsSettingsHolder"
  ]
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "destroy", 
    "disable", 
    "enable", 
    "enableAutoRotation", 
    "enableHorizontalStabilizerRuntime", 
    "focusOnPos", 
    "forceFullStabilization", 
    "getDesiredShotPoint", 
    "getShotPoint", 
    "getZoom", 
    "gunPitch", 
    "handleMovement", 
    "onActiveGunChanged", 
    "onSiegeStateChanged", 
    "overrideZoom", 
    "resetIdealDirection", 
    "setTransitionTime", 
    "turretYaw", 
    "update"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.DualGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.DualGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.DualGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.DualGunAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.DualGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.DualGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.DualGunAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.DualGunAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onActiveGunChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onActiveGunChanged(self: BigWorld.DualGunAimingSystem, arg0: int, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.DualGunAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.DualGunAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.DualGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.setTransitionTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTransitionTime(arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.DualGunAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "disable", 
    "enable", 
    "handleMovement", 
    "overrideZoom", 
    "update"
  ], 
  "bases": [
    "BigWorld.DualGunAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.DualGunAimingSystemRemote) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.DualGunAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.DualGunAimingSystemRemote, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.DualGunAimingSystemRemote, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.DualGunAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_aimingSystemClass", 
    "_readConfigs"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera"
  ]
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._aimingSystemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "_DEFAULT_CLIP_PLANE_SCALE", 
    "_DEFAULT_FOV", 
    "_DEFAULT_MAX_ACCELERATION_DURATION", 
    "_DYNAMIC_ENABLED", 
    "_FILTER_LENGTH", 
    "_MIN_REL_SPEED_ACC_SMOOTHING", 
    "_SNIPER_ZOOM_LEVEL", 
    "_SniperCamera__aimOffset", 
    "_SniperCamera__applyNoiseImpulse", 
    "_SniperCamera__applySerializedZoom", 
    "_SniperCamera__applyZoom", 
    "_SniperCamera__calcAimOffset", 
    "_SniperCamera__calcCurOscillatorAcceleration", 
    "_SniperCamera__cameraUpdate", 
    "_SniperCamera__getZooms", 
    "_SniperCamera__isPositionUnderwater", 
    "_SniperCamera__rotateAndZoom", 
    "_SniperCamera__setupCamera", 
    "_SniperCamera__setupZoom", 
    "_SniperCamera__showVehicle", 
    "_SniperCamera__updateCrosshairMatrix", 
    "_SniperCamera__updateOscillators", 
    "_SniperCamera__updateZoom", 
    "_SniperCamera__waitVehicle", 
    "_SniperCamera__zoomFactor", 
    "_aimingSystemClass", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_updateSettingsFromServer", 
    "aimingSystem", 
    "applyDistantImpulse", 
    "applyImpulse", 
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "isCameraDynamic", 
    "onRecreateDevice", 
    "reload", 
    "setMaxZoom", 
    "setSniperZoomSettings", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applySerializedZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcAimOffset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__cameraUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__getZooms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__isPositionUnderwater

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__rotateAndZoom

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupCamera

- Kind: method
- Signature: (self, targetPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupZoom

- Kind: method
- Signature: (self, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__showVehicle

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateCrosshairMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__waitVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._aimingSystemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enable

- Kind: method
- Signature: (self, targetPos, saveZoom)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setMaxZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setSniperZoomSettings

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.DualGunCamera.getCameraAsSettingsHolder

- Kind: function
- Signature: (settingsDataSec)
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

- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystemRemote — INHERITS → BigWorld.DualGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunAimingSystem — INHERITS → BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.DualGunCamera — INHERITS → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applySerializedZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__applyZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__getZooms (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__isPositionUnderwater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__rotateAndZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__setupZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__showVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateCrosshairMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__updateZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._SniperCamera__waitVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setMaxZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.setSniperZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera.SniperCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.DualGunCamera — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:37Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 73 relationships.
