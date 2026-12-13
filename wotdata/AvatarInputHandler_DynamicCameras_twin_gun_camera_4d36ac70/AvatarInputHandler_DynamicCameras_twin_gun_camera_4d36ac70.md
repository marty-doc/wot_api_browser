# AvatarInputHandler.DynamicCameras.twin_gun_camera runtime API

- Module: AvatarInputHandler.DynamicCameras.twin_gun_camera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:22Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.twin_gun_camera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BigWorld", 
    "SniperCamera", 
    "TwinGunAimingSystem", 
    "TwinGunAimingSystemRemote", 
    "TwinGunCamera", 
    "absolute_import", 
    "getCameraAsSettingsHolder"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera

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

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applySerializedZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyZoom

- Kind: method
- Signature: (self, zoomFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcAimOffset

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__cameraUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__getZooms

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__isPositionUnderwater

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__rotateAndZoom

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupCamera

- Kind: method
- Signature: (self, targetPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupZoom

- Kind: method
- Signature: (self, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__showVehicle

- Kind: method
- Signature: (self, show)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateCrosshairMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__waitVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._aimingSystemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enable

- Kind: method
- Signature: (self, targetPos, saveZoom)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setMaxZoom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setSniperZoomSettings

- Kind: method
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem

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
    "BigWorld.DualGunAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

destroy(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.TwinGunAimingSystem, target: Vector3, cb: BW::ScriptObject = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableAutoRotation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableAutoRotation(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableHorizontalStabilizerRuntime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enableHorizontalStabilizerRuntime(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.TwinGunAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.forceFullStabilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

forceFullStabilization(self: BigWorld.TwinGunAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.TwinGunAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.TwinGunAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.gunPitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.TwinGunAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onActiveGunChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onActiveGunChanged(self: BigWorld.TwinGunAimingSystem, arg0: List[int], arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onSiegeStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

onSiegeStateChanged(self: BigWorld.TwinGunAimingSystem, arg0: int) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.TwinGunAimingSystem, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.resetIdealDirection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

resetIdealDirection(self: BigWorld.TwinGunAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.setTransitionTime

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTransitionTime(arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.turretYaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.TwinGunAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote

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
    "BigWorld.TwinGunAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.TwinGunAimingSystemRemote) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.TwinGunAimingSystemRemote, arg0: Vector3, arg1: BW::ScriptObject) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.TwinGunAimingSystemRemote, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.overrideZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideZoom(self: BigWorld.TwinGunAimingSystemRemote, arg0: float) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.TwinGunAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera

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

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._aimingSystemClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera"
}

### AvatarInputHandler.DynamicCameras.twin_gun_camera.getCameraAsSettingsHolder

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

- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applySerializedZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__applyZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__getZooms (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__isPositionUnderwater (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__rotateAndZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__setupZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__showVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateCrosshairMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__updateZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._SniperCamera__waitVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setMaxZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.setSniperZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.SniperCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystemRemote — INHERITS → BigWorld.TwinGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableAutoRotation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.enableHorizontalStabilizerRuntime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.forceFullStabilization (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onActiveGunChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.onSiegeStateChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.overrideZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.resetIdealDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.setTransitionTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.gunPitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem.turretYaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunAimingSystem — INHERITS → BigWorld.DualGunAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._aimingSystemClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.twin_gun_camera.TwinGunCamera — INHERITS → AvatarInputHandler.DynamicCameras.SniperCamera.SniperCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.twin_gun_camera — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:38Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 73 relationships.
