# AvatarInputHandler.DynamicCameras.ArtyCamera runtime API

- Module: AvatarInputHandler.DynamicCameras.ArtyCamera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:37Z
- Symbols: 275
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.ArtyCamera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "AccountSettings", 
    "ArtyAimingSystem", 
    "ArtyAimingSystemRemote", 
    "ArtyCamera", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraSwitcher", 
    "CameraSwitcherCollection", 
    "CameraWithSettings", 
    "GAME", 
    "Hysteresis", 
    "ImpulseReason", 
    "LOG_WARNING", 
    "Matrix", 
    "MatrixProduct", 
    "PositionHysteresis", 
    "SPGAim", 
    "SPGScrollSmoother", 
    "Settings", 
    "SwitchToPlaces", 
    "SwitchTypes", 
    "TRANSITION_DIST_HYSTERESIS", 
    "TimeHysteresis", 
    "Vector2", 
    "Vector3", 
    "_OFFSET_FROM_NEAR_PLANE", 
    "_SEARCH_COLLISION_DEPTH", 
    "absolute_import", 
    "aih_global_binding", 
    "atan2", 
    "cameras", 
    "collideDynamicAndStatic", 
    "copysign", 
    "createOscillatorFromSection", 
    "division", 
    "getCameraAsSettingsHolder", 
    "math_utils", 
    "pi", 
    "readFloat", 
    "readVec2", 
    "slerp", 
    "sqrt"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "aimMatrix", 
    "aimPoint", 
    "direction", 
    "getDesiredShotPoint", 
    "hitPoint"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimMatrix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.getDesiredShotPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getDesiredShotPoint(self: BigWorld.ArtyAimingSystem, terrainOnlyCheck: bool = False) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.hitPoint

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "handleMovement", 
    "overrideCamDist", 
    "update"
  ], 
  "bases": [
    "BigWorld.ArtyAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.ArtyAimingSystemRemote, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.overrideCamDist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideCamDist(self: BigWorld.ArtyAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.ArtyAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "_ArtyCamera__aimOffset", 
    "_ArtyCamera__applyNoiseImpulse", 
    "_ArtyCamera__calculateAimOffset", 
    "_ArtyCamera__calculateIdealState", 
    "_ArtyCamera__cameraUpdate", 
    "_ArtyCamera__choosePitchLevel", 
    "_ArtyCamera__enableSwitchers", 
    "_ArtyCamera__getCameraDirection", 
    "_ArtyCamera__getCollisionTestOrigin", 
    "_ArtyCamera__getDesiredCameraDistance", 
    "_ArtyCamera__handleMovement", 
    "_ArtyCamera__interpolateStates", 
    "_ArtyCamera__resolveCollisions", 
    "_ArtyCamera__switchersDistRange", 
    "_ArtyCamera__updateOscillator", 
    "_ArtyCamera__updateTime", 
    "_ArtyCamera__updateTrajectoryDrawer", 
    "_DYNAMIC_ENABLED", 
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
    "getCamDistRange", 
    "getCamTransitionDist", 
    "getCurrentCamDist", 
    "getDistRatio", 
    "isCameraDynamic", 
    "teleport", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateAimOffset

- Kind: method
- Signature: (self, aimWorldPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateIdealState

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__choosePitchLevel

- Kind: method
- Signature: (self, aimPoint)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__enableSwitchers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCameraDirection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCollisionTestOrigin

- Kind: method
- Signature: (self, aimPoint, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getDesiredCameraDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__handleMovement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__interpolateStates

- Kind: method
- Signature: (self, deltaTime, rotation, desiredDistance, collisionDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__resolveCollisions

- Kind: method
- Signature: (self, aimPoint, distance, direction)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__switchersDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateOscillator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTrajectoryDrawer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamTransitionDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCurrentCamDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getDistRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.teleport

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CONTROLS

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.CTRL_MODE_NAME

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.adjustImpulse

- Kind: method
- Signature: (self, impulse, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.readImpulsesConfig

- Kind: method
- Signature: (self, rootDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CameraSwitcher__clearTimeout", 
    "_CameraSwitcher__hasTimeout", 
    "_CameraSwitcher__intervalToSwitch", 
    "_CameraSwitcher__lastDist", 
    "_CameraSwitcher__lastScrollTime", 
    "_CameraSwitcher__setTimeout", 
    "_CameraSwitcher__switchFromDist", 
    "_CameraSwitcher__switchToName", 
    "_CameraSwitcher__switchToPlaceType", 
    "_CameraSwitcher__switchToPos", 
    "_CameraSwitcher__switchType", 
    "_CameraSwitcher__timeoutCallback", 
    "_CameraSwitcher__timeoutTime", 
    "_CameraSwitcher__transitionValue", 
    "_INTERVAL_TO_SWITCH", 
    "_TIMEOUT_TIME", 
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "needToSwitch"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__clearTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__setTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__switchFromDist

- Kind: method
- Signature: (self, zValue, dist, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getDistLimitationForSwitch

- Kind: method
- Signature: (self, minValue, maxValue, transitionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getSwitchParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.needToSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "getDistLimitationForSwitch", 
    "getSwitchParams", 
    "isEnabled", 
    "needToSwitch", 
    "setIsEnabled"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getDistLimitationForSwitch

- Kind: method
- Signature: (self, minValue, maxValue, transitionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getSwitchParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.needToSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.setIsEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._baseCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._cfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._reloadConfigs

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._userCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.GAME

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_dist", 
    "check", 
    "threshold", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis._dist

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.check

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.threshold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.update

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.ImpulseReason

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "a", 
    "b"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.a

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.b

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dist"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis._dist

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGAim

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AIM_ENTRANCE_MODE", 
    "AUTO_CHANGE_AIM_MODE", 
    "SHOTS_RESULT_INDICATOR", 
    "SPG_SCALE_WIDGET", 
    "SPG_STRATEGIC_CAM_MODE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_SPGScrollSmoother__easing", 
    "_SPGScrollSmoother__isEnabled", 
    "_SPGScrollSmoother__isStarted", 
    "_SPGScrollSmoother__smoothingTime", 
    "_SPGScrollSmoother__targetValue", 
    "getCurrentValue", 
    "moveTo", 
    "setIsEnabled", 
    "setTime", 
    "start", 
    "stop", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.getCurrentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.moveTo

- Kind: method
- Signature: (self, value, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setIsEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setTime

- Kind: method
- Signature: (self, smoothingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.start

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.update

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "TO_NEAR_POS", 
    "TO_RELATIVE_POS", 
    "TO_TRANSITION_DIST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "FROM_MAX_DIST", 
    "FROM_MIN_DIST", 
    "FROM_TRANSITION_DIST_AS_MAX", 
    "FROM_TRANSITION_DIST_AS_MIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.TRANSITION_DIST_HYSTERESIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_dist"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis"
  ]
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis._dist

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3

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

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera._OFFSET_FROM_NEAR_PLANE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera._SEARCH_COLLISION_DEPTH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.atan2

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

atan2(y, x)

Return the arc tangent (measured in radians) of y/x.
Unlike atan(y/x), the signs of both x and y are considered.

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.collideDynamicAndStatic

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.copysign

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

copysign(x, y)

Return x with the sign of y.

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.createOscillatorFromSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.getCameraAsSettingsHolder

- Kind: function
- Signature: (settingsDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.pi

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.readVec2

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.slerp

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

slerp(arg0: Matrix, arg1: Matrix, arg2: float) -> Matrix


Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.ArtyCamera.sqrt

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

sqrt(x)

Return the square root of x.

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.overrideCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystemRemote — INHERITS → BigWorld.ArtyAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.getDesiredShotPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimMatrix (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.aimPoint (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.direction (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem.hitPoint (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyAimingSystem — INHERITS → BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__calculateIdealState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__choosePitchLevel (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__enableSwitchers (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCameraDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getCollisionTestOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__getDesiredCameraDistance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__interpolateStates (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__resolveCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__switchersDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateOscillator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._ArtyCamera__updateTrajectoryDrawer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCamTransitionDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getCurrentCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.getDistRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.teleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ArtyCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraDynamicConfig — INHERITS → __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.isEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcherCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__clearTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__setTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher._CameraSwitcher__switchFromDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.CameraWithSettings — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.GAME — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis._dist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.check (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis.threshold (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.ImpulseReason — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.a (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct.b (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.MatrixProduct — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis._dist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.PositionHysteresis — INHERITS → AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGAim — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.getCurrentValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.moveTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.setTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SPGScrollSmoother — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchToPlaces — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.SwitchTypes — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis._dist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.TimeHysteresis — INHERITS → AvatarInputHandler.DynamicCameras.ArtyCamera.Hysteresis (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ArtyCamera.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ArtyCamera — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera — IMPORTS → Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.ArtyCamera — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:37Z | runtime_introspection | Read-only REPL inventory: 275 symbols and 267 relationships.
