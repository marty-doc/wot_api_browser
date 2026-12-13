# AvatarInputHandler.DynamicCameras.free_camera runtime API

- Module: AvatarInputHandler.DynamicCameras.free_camera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:21Z
- Symbols: 258
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.free_camera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CameraWithSettings", 
    "CommandMapping", 
    "FreeVideoCamera", 
    "GUI", 
    "IBattleSessionProvider", 
    "KeySensor", 
    "Keys", 
    "LOG_WARNING", 
    "Math", 
    "ResMgr", 
    "Settings", 
    "Vector3", 
    "VideoCamera", 
    "_AlignerToLand", 
    "_DEFAULT_SPEED_LEVEL_LIMITS", 
    "_InertiaScalar", 
    "_SensitivityLimit", 
    "_SensitivityLimitKeySensor", 
    "_VariableHeightAlignerToLand", 
    "_logger", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "division", 
    "getCameraAsSettingsHolder", 
    "getVirtualKey", 
    "isPlayerAvatar", 
    "lmap", 
    "logging", 
    "math", 
    "math_utils", 
    "random", 
    "readFloat"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CONTROLS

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

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings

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

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._baseCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._cfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._reloadConfigs

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._userCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_FreeVideoCamera__getSideCollisions", 
    "_FreeVideoCamera__handleAdvancedCollision", 
    "_FreeVideoCamera__initMovementSensors", 
    "_FreeVideoCamera__onMappingChanged", 
    "_FreeVideoCamera__raycastTo", 
    "_FreeVideoCamera__readCollisionSettings", 
    "_FreeVideoCamera__updateProperties", 
    "_applyMouseSensitivityFromAccount", 
    "_checkSpaceBounds", 
    "_getConfigsKey", 
    "_getMouseSensitivitySettingKey", 
    "_handleCollision", 
    "_isKeyPressed", 
    "_makeCfg", 
    "_readBaseCfg", 
    "_readCfg", 
    "_readConfigs", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readUserCfg", 
    "_update", 
    "aimingSystem", 
    "camera", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "reload", 
    "setHeight", 
    "setMinMaxHeight", 
    "setUserConfigValue", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.VideoCamera.VideoCamera", 
    "AvatarInputHandler.DynamicCameras.CameraWithSettings"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__getSideCollisions

- Kind: method
- Signature: (self, lookPoint, pos, rightVector, raycastSideOffset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision

- Kind: method
- Signature: (self, pos, lookDir, vel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__initMovementSensors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__raycastTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__readCollisionSettings

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__updateProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._checkSpaceBounds

- Kind: method
- Signature: (self, startPos, endPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._handleCollision

- Kind: method
- Signature: (self, vel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._isKeyPressed

- Kind: method
- Signature: (self, mapping, defaultKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readCfg

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readMovementSettings

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readRotationSettings

- Kind: method
- Signature: (self, configDataSec, rotationMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.getAlignerToLandClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setHeight

- Kind: method
- Signature: (self, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setMinMaxHeight

- Kind: method
- Signature: (self, minHeight, maxHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider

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

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider"
}

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor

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

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.addVelocity

- Kind: method
- Signature: (self, velocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.evaluateSensitivityKeys

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.reset

- Kind: method
- Signature: (self, defaultVelocity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.resetKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera.KeySensor.update

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.KeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3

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

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.Vector3"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "_VideoCamera__calcCurrentDeltaAdjusted", 
    "_VideoCamera__calcFov", 
    "_VideoCamera__clampPR", 
    "_VideoCamera__clampYPR", 
    "_VideoCamera__getAlignedToPointPosition", 
    "_VideoCamera__getLookAtYPR", 
    "_VideoCamera__getMovementDirections", 
    "_VideoCamera__inertialMovement", 
    "_VideoCamera__processBindToVehicleKey", 
    "_VideoCamera__resetSenses", 
    "_VideoCamera__simpleMovement", 
    "_VideoCamera__switchBind", 
    "_VideoCamera__toggleView", 
    "_VideoCamera__updateSenses", 
    "_alignHeightUpdate", 
    "_checkSpaceBounds", 
    "_handleCollision", 
    "_handleKeySwitches", 
    "_handleMoveAndSensitivityKeys", 
    "_readCfg", 
    "_readMovementSettings", 
    "_readRotationSettings", 
    "_readZoomSettings", 
    "_setupCameraViewProvider", 
    "_update", 
    "applyImpulse", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "getAlignerToLandClass", 
    "getBasisMProv", 
    "getCameraTransition", 
    "getReasonsAffectCameraDirectly", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "handleMouseEvent", 
    "position", 
    "resetMovement", 
    "setViewMatrix"
  ], 
  "bases": [
    "AvatarInputHandler.cameras.ICamera", 
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampPR

- Kind: method
- Signature: (self, ypr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampYPR

- Kind: method
- Signature: (self, ypr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getAlignedToPointPosition

- Kind: method
- Signature: (self, rotationMat)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getLookAtYPR

- Kind: method
- Signature: (self, lookAtPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getMovementDirections

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__inertialMovement

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__processBindToVehicleKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__resetSenses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__simpleMovement

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__switchBind

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__toggleView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__updateSenses

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._alignHeightUpdate

- Kind: method
- Signature: (self, currentPosition, shift)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._checkSpaceBounds

- Kind: method
- Signature: (self, startPos, endPos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleCollision

- Kind: method
- Signature: (self, vel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleKeySwitches

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleMoveAndSensitivityKeys

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readCfg

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readMovementSettings

- Kind: method
- Signature: (self, configDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readRotationSettings

- Kind: method
- Signature: (self, configDataSec, rotationMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readZoomSettings

- Kind: method
- Signature: (self, configDataSec, zoomMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._setupCameraViewProvider

- Kind: method
- Signature: (self, yprRotation, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.create

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.enable

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getAlignerToLandClass

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getBasisMProv

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getCameraTransition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getReasonsAffectCameraDirectly

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleMouseEvent

- Kind: method
- Signature: (self, dx, dy, dz)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.position

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.resetMovement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.setViewMatrix

- Kind: method
- Signature: (self, matrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera.VideoCamera"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "MIN_HEIGHT", 
    "_getLandAt", 
    "desiredHeightShift", 
    "disable", 
    "enable", 
    "enableWithFixedHeight", 
    "enabled", 
    "getAlignedPosition", 
    "ignoreTerrain", 
    "setupLandFindingConfig", 
    "updateLandHeight"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand._getLandAt

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.desiredHeightShift

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enableWithFixedHeight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.getAlignedPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.ignoreTerrain

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.setupLandFindingConfig

- Kind: method
- Signature: (self, upPointDistance, downPointDistance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.updateLandHeight

- Kind: method
- Signature: (self, pos, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "integrate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar.integrate

- Kind: method
- Signature: (self, thrustToAdd, currentVelocity, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar"
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_SensitivityLimit__applySpeedSensitivity", 
    "guiSessionProvider", 
    "handleKeyEvent", 
    "setSpeedSensitivity"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit._SensitivityLimit__applySpeedSensitivity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit"
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit"
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.setSpeedSensitivity

- Kind: method
- Signature: (self, index, sensitivity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit"
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "evaluateSensitivityKeys", 
    "handleKeyEvent", 
    "reloadKeySettings", 
    "setCallback"
  ], 
  "bases": [
    "AvatarInputHandler.VideoCamera.KeySensor"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.evaluateSensitivityKeys

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.handleKeyEvent

- Kind: method
- Signature: (self, key, isDown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.reloadKeySettings

- Kind: method
- Signature: (self, newKeyMappings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.setCallback

- Kind: method
- Signature: (self, callback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor"
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DEFAULT_MAX_HEIGHT_CAMERA", 
    "_DEFAULT_MIN_HEIGHT_CAMERA", 
    "_VariableHeightAlignerToLand__isWaterCloser", 
    "_getLandAt", 
    "enableWithFixedHeight", 
    "getAlignedPosition", 
    "setCollisionSkipFlags", 
    "setMinMaxHeight", 
    "updateLandHeight"
  ], 
  "bases": [
    "AvatarInputHandler.VideoCamera._AlignerToLand"
  ]
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._VariableHeightAlignerToLand__isWaterCloser

- Kind: method
- Signature: (self, position, waterDist, terrainCollision)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._getLandAt

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.enableWithFixedHeight

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.getAlignedPosition

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setCollisionSkipFlags

- Kind: method
- Signature: (self, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setMinMaxHeight

- Kind: method
- Signature: (self, minHeight, maxHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.updateLandHeight

- Kind: method
- Signature: (self, pos, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand"
}

### AvatarInputHandler.DynamicCameras.free_camera._logger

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

### AvatarInputHandler.DynamicCameras.free_camera.getCameraAsSettingsHolder

- Kind: function
- Signature: (settingsDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.free_camera.getVirtualKey

- Kind: function
- Signature: (command)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.free_camera.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.free_camera.lmap

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

map(function, sequence[, sequence, ...]) -> list

Return a list of the results of applying the function to the items of
the argument sequence(s).  If more than one sequence is given, the
function is called with an argument list consisting of the corresponding
item of each sequence, substituting None for missing values when not all
sequences have the same length.  If the function is None, return a list of
the items of the sequence (or a list of tuples if more than one sequence).

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.free_camera.readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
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

- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.CameraWithSettings — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__getSideCollisions (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__handleAdvancedCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__initMovementSensors (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__onMappingChanged (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__raycastTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__readCollisionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._FreeVideoCamera__updateProperties (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._isKeyPressed (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setMinMaxHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.FreeVideoCamera — INHERITS → AvatarInputHandler.VideoCamera.VideoCamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.exit (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getCtx (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.battleCache (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.dynamic (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.invitations (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider.shared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.KeySensor.addVelocity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.KeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.KeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.KeySensor.reset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.KeySensor.resetKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.KeySensor.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.KeySensor — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcCurrentDeltaAdjusted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__calcFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__clampYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getAlignedToPointPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getLookAtYPR (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__getMovementDirections (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__inertialMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__processBindToVehicleKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__resetSenses (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__simpleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__switchBind (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__toggleView (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._VideoCamera__updateSenses (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._alignHeightUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._checkSpaceBounds (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleCollision (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleKeySwitches (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._handleMoveAndSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readMovementSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readRotationSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._readZoomSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._setupCameraViewProvider (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera._update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getAlignerToLandClass (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getBasisMProv (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getCameraTransition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.getReasonsAffectCameraDirectly (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.handleMouseEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.resetMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.setViewMatrix (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera.VideoCamera.position (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera.VideoCamera — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand._getLandAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enableWithFixedHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.getAlignedPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.setupLandFindingConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.updateLandHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.desiredHeightShift (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand.ignoreTerrain (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.free_camera._AlignerToLand — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar.integrate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._InertiaScalar — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.evaluateSensitivityKeys (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.reloadKeySettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor.setCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimitKeySensor — INHERITS → AvatarInputHandler.VideoCamera.KeySensor (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit._SensitivityLimit__applySpeedSensitivity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.handleKeyEvent (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit.setSpeedSensitivity (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._SensitivityLimit — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._VariableHeightAlignerToLand__isWaterCloser (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand._getLandAt (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.enableWithFixedHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.getAlignedPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setCollisionSkipFlags (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.setMinMaxHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand.updateLandHeight (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.free_camera._VariableHeightAlignerToLand — INHERITS → AvatarInputHandler.VideoCamera._AlignerToLand (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.free_camera — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → CommandMapping (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → GUI (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → Keys (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → ResMgr (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → helpers.dependency (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → logging (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → math_utils (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.free_camera — IMPORTS → random (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:37Z | runtime_introspection | Read-only REPL inventory: 258 symbols and 268 relationships.
