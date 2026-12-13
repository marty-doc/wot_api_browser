# AvatarInputHandler.DynamicCameras runtime API

- Module: AvatarInputHandler.DynamicCameras
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:20Z
- Symbols: 197
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "AccelerationSmoother", 
    "AccountSettings", 
    "ArcadeCamera", 
    "ArtyCamera", 
    "BigWorld", 
    "CameraDynamicConfig", 
    "CameraWithSettings", 
    "DualGunCamera", 
    "ICamera", 
    "ISettingsCore", 
    "ImpulseReason", 
    "Math", 
    "Matrix", 
    "SPGScrollSmoother", 
    "SniperCamera", 
    "StrategicCamera", 
    "Vector3", 
    "absolute_import", 
    "arcade_camera_helper", 
    "calcYawPitchDelta", 
    "camera_switcher", 
    "createCrosshairMatrix", 
    "createOscillatorFromSection", 
    "defaultdict", 
    "dependency", 
    "free_camera", 
    "kill_cam_camera", 
    "math", 
    "math_utils", 
    "prebattle_highlights_camera", 
    "readFloat", 
    "readVec3", 
    "twin_gun_camera", 
    "viewitems"
  ]
}

### AvatarInputHandler.DynamicCameras.AccelerationSmoother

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

### AvatarInputHandler.DynamicCameras.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.acceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.hasChangedDirection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.maxAllowedAcceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.timeLapsed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.AccelerationSmoother.update

- Kind: method
- Signature: (self, vehicle, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccelerationSmoother"
}

### AvatarInputHandler.DynamicCameras.AccountSettings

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

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig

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

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig.adjustImpulse

- Kind: method
- Signature: (self, impulse, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.CameraDynamicConfig.readImpulsesConfig

- Kind: method
- Signature: (self, rootDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings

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

### AvatarInputHandler.DynamicCameras.CameraWithSettings._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._baseCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._cfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._reloadConfigs

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings._userCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.CameraWithSettings.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.ICamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "applyDistantImpulse", 
    "applyImpulse", 
    "autoUpdate", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getConfigValue", 
    "getReasonsAffectCameraDirectly", 
    "getUserConfigValue", 
    "setUserConfigValue", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ICamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.autoUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ICamera.update

- Kind: method
- Signature: (self, dx, dy, dz, updatedByKeyboard)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ICamera"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.ISettingsCore"
}

### AvatarInputHandler.DynamicCameras.ImpulseReason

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

### AvatarInputHandler.DynamicCameras.Matrix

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

### AvatarInputHandler.DynamicCameras.Matrix.applyPoint

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.applyToAxis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.applyToOrigin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.applyV4Point

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.applyVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.determinant

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

get(self: Math.Matrix, arg0: int, arg1: int) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.getElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.invert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.invertOrthonormal

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.lookAt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.orthogonalProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.perspectiveProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.postMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.preMultiply

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.roll

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setElement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setIdentity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setRotateX

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setRotateY

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setRotateYPR

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setRotateZ

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setScale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setTranslate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.setZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.translation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.Matrix.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Matrix"
}

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother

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

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.getCurrentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.moveTo

- Kind: method
- Signature: (self, value, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setIsEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setTime

- Kind: method
- Signature: (self, smoothingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.start

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.SPGScrollSmoother.update

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.Vector3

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

### AvatarInputHandler.DynamicCameras.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.Vector3"
}

### AvatarInputHandler.DynamicCameras.calcYawPitchDelta

- Kind: function
- Signature: (cfg, curSense, dx, dy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.createCrosshairMatrix

- Kind: function
- Signature: (offsetFromNearPlane)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.createOscillatorFromSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### AvatarInputHandler.DynamicCameras.readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.readVec3

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- AvatarInputHandler.DynamicCameras.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccelerationSmoother._AccelerationSmoother__setMaxAllowedAcc (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccelerationSmoother.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccelerationSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.AccelerationSmoother.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.AccelerationSmoother.hasChangedDirection (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.AccelerationSmoother.maxAllowedAcceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.AccelerationSmoother.timeLapsed (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.AccelerationSmoother — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraDynamicConfig — INHERITS → __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.CameraWithSettings — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.autoUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ICamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ICamera — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.applySetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.applySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.applyStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.clearStorages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.confirmChanges (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.fini (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.getApplyMethod (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.getSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.init (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.isSettingChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.packSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.previewSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.revertSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ISettingsCore.interfaceScale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ISettingsCore.isReady (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ISettingsCore.options (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ISettingsCore.serverSettings (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.ISettingsCore.storages (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.ImpulseReason — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.applyPoint (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.applyToAxis (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.applyToOrigin (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.applyV4Point (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.applyVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.get (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.getElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.invert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.invertOrthonormal (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.lookAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.orthogonalProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.perspectiveProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.postMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.preMultiply (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setElement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setIdentity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setRotateX (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setRotateY (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setRotateYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setRotateZ (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setScale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setTranslate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Matrix.setZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Matrix.determinant (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Matrix.isMirrored (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Matrix.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Matrix.roll (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Matrix.scale (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Matrix.translation (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Matrix.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Matrix — INHERITS → Math.MatrixProvider (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SPGScrollSmoother.getCurrentValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SPGScrollSmoother.moveTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SPGScrollSmoother.setTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SPGScrollSmoother.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SPGScrollSmoother.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.SPGScrollSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.SPGScrollSmoother — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.ArcadeCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.ArtyCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.DualGunCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.SniperCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.StrategicCamera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.arcade_camera_helper (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.camera_switcher (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.free_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.kill_cam_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.prebattle_highlights_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → AvatarInputHandler.DynamicCameras.twin_gun_camera (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:37Z | runtime_introspection | Read-only REPL inventory: 197 symbols and 206 relationships.
