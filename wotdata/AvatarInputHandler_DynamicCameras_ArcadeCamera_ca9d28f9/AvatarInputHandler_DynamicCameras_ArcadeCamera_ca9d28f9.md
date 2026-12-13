# AvatarInputHandler.DynamicCameras.ArcadeCamera runtime API

- Module: AvatarInputHandler.DynamicCameras.ArcadeCamera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:37Z
- Symbols: 412
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.ArcadeCamera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "AccelerationSmoother", 
    "AccountSettings", 
    "AimingSystems", 
    "ArcadeAimingSystem", 
    "ArcadeAimingSystemRemote", 
    "ArcadeCamera", 
    "ArcadeCameraEpic", 
    "ArcadeCameraState", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraWithSettings", 
    "CollideAnimatorEasing", 
    "CollisionVolumeGroup", 
    "ENABLE_INPUT_ROTATION_INERTIA", 
    "EScrollDir", 
    "EXPONENTIAL_EASING", 
    "FovExtended", 
    "GAME", 
    "GUI", 
    "ISettingsCache", 
    "ImpulseReason", 
    "KeySensor", 
    "Keys", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "Math", 
    "Matrix", 
    "MinMax", 
    "OverScrollProtector", 
    "Settings", 
    "TimeDeltaMeter", 
    "VOLUME_GROUPS_NAMES", 
    "Vector2", 
    "Vector3", 
    "Vector4", 
    "ZoomStateSwitcher", 
    "_COLLIDE_ANIM_DIST", 
    "_COLLIDE_ANIM_INTERVAL", 
    "_DEFAULT_ZOOM_DURATION", 
    "_INERTIA_EASING", 
    "_InputInertia", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "calcYawPitchDelta", 
    "cameras", 
    "constants", 
    "createOscillatorFromSection", 
    "dependency", 
    "division", 
    "event_dispatcher", 
    "getCameraAsSettingsHolder", 
    "logging", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "readFloat", 
    "readVec2", 
    "refineVehicleMProv"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_AccelerationSmoother__setMaxAllowedAcc", 
    "acceleration", 
    "hasChangedDirection", 
    "maxAllowedAcceleration", 
    "reset", 
    "timeLapsed", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.acceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.hasChangedDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.maxAllowedAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.timeLapsed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.update

- Kind: method
- Signature: (self, vehicle, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "addVolumeGroup", 
    "adjustDistanceFromFocus", 
    "aimMatrix", 
    "cursorShouldCheckCollisions", 
    "distanceFromFocus", 
    "enable", 
    "focusOnPos", 
    "getDesiredShotPoint", 
    "getPivotSettings", 
    "getShotPoint", 
    "getThirdPersonShotPoint", 
    "getZoom", 
    "handleMovement", 
    "idealMatrix", 
    "initAdvancedCollider", 
    "pitch", 
    "positionAboveVehicleProv", 
    "setAimingLimits", 
    "setAnglesRange", 
    "setDynamicCollisions", 
    "setMinDistanceForShotPointCalc", 
    "setPivotSettings", 
    "update", 
    "vehicleMProv", 
    "yaw"
  ], 
  "bases": [
    "BigWorld.IAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.addVolumeGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

addVolumeGroup(self: BigWorld.ArcadeAimingSystem, arg0: ColliderVolumeGroup) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.adjustDistanceFromFocus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

adjustDistanceFromFocus(self: BigWorld.ArcadeAimingSystem, arg0: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.aimMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.cursorShouldCheckCollisions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cursorShouldCheckCollisions(self: BigWorld.ArcadeAimingSystem, shouldCheckCollisions: bool = True) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.distanceFromFocus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

enable(self: BigWorld.ArcadeAimingSystem, targetPos: Optional[Vector3] = None, turretYaw: Optional[float] = None, gunPitch: Optional[float] = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.focusOnPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

focusOnPos(self: BigWorld.ArcadeAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getPivotSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getPivotSettings(self: BigWorld.ArcadeAimingSystem) -> Tuple[float, float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getShotPoint(self: BigWorld.ArcadeAimingSystem) -> Optional[Vector3]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getThirdPersonShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getThirdPersonShotPoint(self: BigWorld.ArcadeAimingSystem) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getZoom

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getZoom(self: BigWorld.ArcadeAimingSystem) -> Optional[float]


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.idealMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.initAdvancedCollider

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

initAdvancedCollider(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float, arg2: float, arg3: float, arg4: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.positionAboveVehicleProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAimingLimits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setAimingLimits(self: BigWorld.ArcadeAimingSystem, limits: Optional[Vector2] = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAnglesRange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setAnglesRange(self: BigWorld.ArcadeAimingSystem, arg0: Tuple[float, float]) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setDynamicCollisions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setDynamicCollisions(self: BigWorld.ArcadeAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setMinDistanceForShotPointCalc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setMinDistanceForShotPointCalc(self: BigWorld.ArcadeAimingSystem, distance: Optional[float] = None) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setPivotSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPivotSettings(self: BigWorld.ArcadeAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.ArcadeAimingSystem, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "handleMovement", 
    "update"
  ], 
  "bases": [
    "BigWorld.ArcadeAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.ArcadeAimingSystemRemote, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.ArcadeAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera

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

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimOffset

- Kind: method
- Signature: (self, oscillationsZoomMultiplier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcFocalPoint

- Kind: method
- Signature: (self, shotPoint, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcRelativeDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__changeZoomState

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__checkNewDistance

- Kind: method
- Signature: (self, newDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getVehicleMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__isSettingsEnabled

- Kind: method
- Signature: (self, settingsKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__keepCameraOrientation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__onRecreateDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCamera

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraAimPoint

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraPosition

- Kind: method
- Signature: (self, relativeToVehiclePosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setVehicleMProv

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraProviders

- Kind: method
- Signature: (self, vehicleMProv)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAngles

- Kind: method
- Signature: (self, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateCollideAnimator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateOscillators

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._createCamera

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getFovRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._setDynamicCollisions

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateCameraSettings

- Kind: method
- Signature: (self, newDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateProperties

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.angles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.cloneState

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.focusOnPos

- Kind: method
- Signature: (self, preferredPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getPivotSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getTargetMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.handleKeyEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.inputInertiaTeleport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCamInTransition

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isInArcadeZoomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reinitMatrix

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.restartCameraTransition

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setCameraDistance

- Kind: method
- Signature: (self, distance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setPivotSettings

- Kind: method
- Signature: (self, heightAboveBase, focusRadius)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setToVehicleDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setYawPitch

- Kind: method
- Signature: (self, yaw, pitch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.shiftCamPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.vehicleMProv

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getConfigsKey", 
    "reload"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ArcadeCameraState(camDist, zoomSwitcherState)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "camDist", 
    "zoomSwitcherState"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ArcadeCameraState object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ArcadeCameraState object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState.camDist

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState.zoomSwitcherState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CONTROLS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "REASONS_AS_STR", 
    "_CameraDynamicConfig__readReasonProjection", 
    "adjustImpulse", 
    "readImpulsesConfig"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.adjustImpulse

- Kind: method
- Signature: (self, impulse, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.readImpulsesConfig

- Kind: method
- Signature: (self, rootDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CameraWithSettings__baseConfigs", 
    "_CameraWithSettings__configs", 
    "_CameraWithSettings__userConfigs", 
    "_applyMouseSensitivityFromAccount", 
    "_baseCfg", 
    "_cfg", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleSettingsChange", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readConfigs", 
    "_readUserCfg", 
    "_reloadConfigs", 
    "_updateSettingsFromServer", 
    "_userCfg", 
    "create", 
    "destroy", 
    "getConfigValue", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "settingsCore"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._baseCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._cfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._reloadConfigs

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._userCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.start

- Kind: method
- Signature: (self, distance, interval)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "fromSection"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup.fromSection

- Kind: method
- Signature: (dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ENABLE_INPUT_ROTATION_INERTIA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "IN", 
    "OUT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "convertDZ"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir.convertDZ

- Kind: method
- Signature: (dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.EXPONENTIAL_EASING

- Kind: function
- Signature: (start, end, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_FovExtended__getActualDefaultVerticalFov", 
    "_FovExtended__instance", 
    "_FovExtended__setEnabled", 
    "_FovExtended__setHorizontalFov", 
    "actualDefaultVerticalFov", 
    "arNormal", 
    "arWide", 
    "calculateVerticalFov", 
    "clampFov", 
    "enabled", 
    "getFovAbsoluteValue", 
    "horizontalFov", 
    "instance", 
    "refreshFov", 
    "resetFov", 
    "setFovByAbsoluteValue", 
    "setFovByMultiplier"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setHorizontalFov

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.actualDefaultVerticalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.calculateVerticalFov

- Kind: method
- Signature: (horizontalFovValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.clampFov

- Kind: method
- Signature: (fov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.getFovAbsoluteValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.horizontalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.refreshFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.resetFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByAbsoluteValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByMultiplier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.GAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "clear", 
    "delSettings", 
    "fini", 
    "getSectionSettings", 
    "getSetting", 
    "getVersion", 
    "init", 
    "isSynced", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "setSectionSettings", 
    "setSettings", 
    "setVersion", 
    "settings", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.delSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getSectionSettings

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getSetting

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getVersion

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.isSynced

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setSectionSettings

- Kind: method
- Signature: (self, section, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setVersion

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ImpulseReason

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "COLLISION", 
    "HE_EXPLOSION", 
    "ME_HIT", 
    "MY_SHOT", 
    "OTHER_SHOT", 
    "PROJECTILE_HIT", 
    "SPLASH", 
    "VEHICLE_EXPLOSION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "addVelocity", 
    "evaluateSensitivityKeys", 
    "handleKeyEvent", 
    "reset", 
    "resetKeys", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.addVelocity

- Kind: method
- Signature: (self, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.evaluateSensitivityKeys

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.reset

- Kind: method
- Signature: (self, defaultVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.resetKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.update

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix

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

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

MinMax(min, max)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "max", 
    "min"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new MinMax object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new MinMax object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.max

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.min

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OverScrollProtector__eScrollDirection", 
    "_OverScrollProtector__interval", 
    "_OverScrollProtector__lastScrollTime", 
    "isProtecting", 
    "reset", 
    "start", 
    "updateOnScroll"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.isProtecting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.start

- Kind: method
- Signature: (self, interval, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.updateOnScroll

- Kind: method
- Signature: (self, eScrollDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2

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

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3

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

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4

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

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector4, arg0: Vector4) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector4, arg0: Vector4) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector4, arg0: Vector4) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector4) -> Vector4


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector4) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector4) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector4, arg0: float) -> Vector4

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector4, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector4, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector4, arg0: Vector4) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector4) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.w

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_NONE_INDEX", 
    "_ZoomStateSwitcher__currentZoomState", 
    "_ZoomStateSwitcher__getState", 
    "_ZoomStateSwitcher__index", 
    "_ZoomStateSwitcher__isEnabledBySettings", 
    "_ZoomStateSwitcher__isIndexValid", 
    "_ZoomStateSwitcher__settings", 
    "_ZoomStateSwitcher__zoomStates", 
    "getCurrentState", 
    "getNextState", 
    "getPrevState", 
    "isEmpty", 
    "loadConfig", 
    "reset", 
    "setCurrentState", 
    "switchToState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__getState

- Kind: method
- Signature: (self, func, startIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getCurrentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getNextState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getPrevState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.loadConfig

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.setCurrentState

- Kind: method
- Signature: (self, zoomState)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.switchToState

- Kind: method
- Signature: (self, stateName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._COLLIDE_ANIM_DIST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._COLLIDE_ANIM_INTERVAL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._DEFAULT_ZOOM_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._INERTIA_EASING

- Kind: function
- Signature: (start, end, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "calcWorldPos", 
    "endZoomMultiplier", 
    "fovZoomMultiplier", 
    "glide", 
    "glideFov", 
    "isGliding", 
    "positionDelta", 
    "teleport", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.calcWorldPos

- Kind: method
- Signature: (self, idealBasisMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.endZoomMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.fovZoomMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.glide

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.glideFov

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.isGliding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.positionDelta

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.teleport

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.update

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia"
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera._logger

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

### AvatarInputHandler.DynamicCameras.ArcadeCamera.calcYawPitchDelta

- Kind: function
- Signature: (cfg, curSense, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.createOscillatorFromSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.getCameraAsSettingsHolder

- Kind: function
- Signature: (settingsDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.readVec2

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArcadeCamera.refineVehicleMProv

- Kind: function
- Signature: (vehicleMProv)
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

- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.hasChangedDirection (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.maxAllowedAcceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother.timeLapsed (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccelerationSmoother — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystemRemote — INHERITS → BigWorld.ArcadeAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.addVolumeGroup (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.adjustDistanceFromFocus (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.cursorShouldCheckCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getThirdPersonShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.getZoom (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.initAdvancedCollider (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAimingLimits (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setAnglesRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setMinDistanceForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.distanceFromFocus (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.idealMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.positionAboveVehicleProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeAimingSystem — INHERITS → BigWorld.IAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraEpic — INHERITS → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState.camDist (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState.zoomSwitcherState (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCameraState — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__adjustMinDistForShotPointCalc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcCurOscillatorAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcFocalPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calcRelativeDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__calculateInputInertiaMinMax (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__changeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__checkNewDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__compareCurrStateSettingsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getAbsoluteDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__getVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__hideCommanderCamHint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__isSettingsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__keepCameraOrientation (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__onRecreateDevice (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraAimPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setCameraPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setVehicleMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraProviders (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__setupCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__startInputInertiaTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateAngles (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateCollideAnimator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateLodBiasForTanks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._ArcadeCamera__updateOscillators (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._createCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getFovRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._setDynamicCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateCameraSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.cloneState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.focusOnPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.getTargetMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.inputInertiaTeleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isInArcadeZoomState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reinitMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.restartCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setPivotSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setToVehicleDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.setYawPitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.shiftCamPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.angles (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.isCamInTransition (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera.vehicleMProv (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ArcadeCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraDynamicConfig — INHERITS → __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CameraWithSettings — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollideAnimatorEasing — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup.fromSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup — INHERITS → AvatarInputHandler.DynamicCameras.ArcadeCamera.CollisionVolumeGroup (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir.convertDZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.EScrollDir — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.FovExtended — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.delSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.fini (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getSectionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.getVersion (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.init (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.isSynced (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setSectionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.setVersion (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.settings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache.waitForSync (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ISettingsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ImpulseReason — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.addVelocity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.resetKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.KeySensor — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.max (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax.min (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.MinMax — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.isProtecting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector.updateOnScroll (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.OverScrollProtector — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.w (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.Vector4 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__getState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isEnabledBySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher._ZoomStateSwitcher__isIndexValid (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getNextState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.getPrevState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.isEmpty (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.loadConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.setCurrentState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher.switchToState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera.ZoomStateSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.calcWorldPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.glide (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.glideFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.isGliding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.teleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.endZoomMultiplier (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.fovZoomMultiplier (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia.positionDelta (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArcadeCamera._InputInertia — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → AvatarInputHandler.AimingSystems (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → gui.battle_control.event_dispatcher (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArcadeCamera — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:37Z | runtime_introspection | Read-only REPL inventory: 412 symbols and 413 relationships.
