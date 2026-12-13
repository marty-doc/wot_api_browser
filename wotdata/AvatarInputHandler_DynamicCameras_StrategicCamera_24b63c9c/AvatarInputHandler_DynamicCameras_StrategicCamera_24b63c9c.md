# AvatarInputHandler.DynamicCameras.StrategicCamera runtime API

- Module: AvatarInputHandler.DynamicCameras.StrategicCamera
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:37:38Z
- Symbols: 255
- Resources: 0

## Runtime symbols

### AvatarInputHandler.DynamicCameras.StrategicCamera

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "CONTROLS", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "CameraDynamicConfig", 
    "CameraSwitcher", 
    "CameraSwitcherCollection", 
    "CameraWithSettings", 
    "FovExtended", 
    "ImpulseReason", 
    "LOG_WARNING", 
    "Math", 
    "SPGScrollSmoother", 
    "Settings", 
    "StrategicAimingSystem", 
    "StrategicAimingSystemRemote", 
    "StrategicCamera", 
    "SwitchToPlaces", 
    "SwitchTypes", 
    "TRANSITION_DIST_HYSTERESIS", 
    "Vector2", 
    "Vector3", 
    "_CAM_YAW_ROUND", 
    "_DistRangeSetting", 
    "absolute_import", 
    "aih_global_binding", 
    "cameras", 
    "constants", 
    "createOscillatorFromSection", 
    "decimal_round", 
    "division", 
    "getCameraAsSettingsHolder", 
    "getWorldRayAndPoint", 
    "math", 
    "math_utils", 
    "namedtuple", 
    "readFloat", 
    "readVec2", 
    "settings_constants"
  ]
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CONTROLS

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CTRL_MODE_NAME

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.adjustImpulse

- Kind: method
- Signature: (self, impulse, reason)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.readImpulsesConfig

- Kind: method
- Signature: (self, rootDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__clearTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__setTimeout

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__switchFromDist

- Kind: method
- Signature: (self, zValue, dist, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getDistLimitationForSwitch

- Kind: method
- Signature: (self, minValue, maxValue, transitionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getSwitchParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.needToSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getDistLimitationForSwitch

- Kind: method
- Signature: (self, minValue, maxValue, transitionValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getSwitchParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.needToSwitch

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.setIsEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._applyMouseSensitivityFromAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._baseCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._cfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._reloadConfigs

- Kind: method
- Signature: (self, dataSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._userCfg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.create

- Kind: method
- Signature: (self, **args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getUserConfigValue

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.setUserConfigValue

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__getActualDefaultVerticalFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setHorizontalFov

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.actualDefaultVerticalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.calculateVerticalFov

- Kind: method
- Signature: (horizontalFovValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.clampFov

- Kind: method
- Signature: (fov)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.enabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.getFovAbsoluteValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.horizontalFov

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.instance

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.refreshFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.resetFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByAbsoluteValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByMultiplier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.ImpulseReason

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.getCurrentValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.moveTo

- Kind: method
- Signature: (self, value, limits)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setIsEnabled

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setTime

- Kind: method
- Signature: (self, smoothingTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.start

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.update

- Kind: method
- Signature: (self, dt)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "clampMinimalAimingRadius", 
    "disable", 
    "getCamYaw", 
    "handleMovement", 
    "setParallaxModeEnabled", 
    "updateTargetPos", 
    "updateYaw"
  ], 
  "bases": [
    "BigWorld.BaseStrategicAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.clampMinimalAimingRadius

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

clampMinimalAimingRadius(self: BigWorld.StrategicAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.disable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

disable(self: BigWorld.StrategicAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.getCamYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getCamYaw(self: BigWorld.StrategicAimingSystem) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.StrategicAimingSystem, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.setParallaxModeEnabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setParallaxModeEnabled(self: BigWorld.StrategicAimingSystem, arg0: bool) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateTargetPos

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateTargetPos(self: BigWorld.StrategicAimingSystem, arg0: Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

updateYaw(self: BigWorld.StrategicAimingSystem) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote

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
    "BigWorld.StrategicAimingSystem"
  ]
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.handleMovement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

handleMovement(self: BigWorld.StrategicAimingSystemRemote, arg0: float, arg1: float) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.overrideCamDist

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

overrideCamDist(self: BigWorld.StrategicAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

update(self: BigWorld.StrategicAimingSystemRemote, arg0: float) -> float


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "ABSOLUTE_VERTICAL_FOV", 
    "_DYNAMIC_ENABLED", 
    "_SMOOTHING_PIVOT_DELTA_FACTOR", 
    "_StrategicCamera__aimOffset", 
    "_StrategicCamera__applyNoiseImpulse", 
    "_StrategicCamera__calcAimOffset", 
    "_StrategicCamera__calcSmoothingPivotDelta", 
    "_StrategicCamera__cameraUpdate", 
    "_StrategicCamera__enableSwitchers", 
    "_StrategicCamera__getActiveDistRangeForArena", 
    "_StrategicCamera__getCameraAcceleration", 
    "_StrategicCamera__getCameraScrollMultiplier", 
    "_StrategicCamera__getDistRange", 
    "_StrategicCamera__getPivotPosition", 
    "_StrategicCamera__getTransitionCamDist", 
    "_StrategicCamera__readDynamicDistRangeData", 
    "_StrategicCamera__updateCameraYaw", 
    "_StrategicCamera__updateOscillator", 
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
    "calcVisibleAreaRatio", 
    "camera", 
    "create", 
    "destroy", 
    "disable", 
    "enable", 
    "enableDynamicCamera", 
    "getCamDistRange", 
    "getCamTransitionDist", 
    "getCurSense", 
    "getCurrentCamDist", 
    "getDistRatio", 
    "isCameraDynamic", 
    "moveToPosition", 
    "reload", 
    "setMaxDist", 
    "teleport", 
    "update", 
    "writeUserPreferences"
  ], 
  "bases": [
    "AvatarInputHandler.DynamicCameras.CameraWithSettings", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__applyNoiseImpulse

- Kind: method
- Signature: (self, noiseMagnitude)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcAimOffset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__cameraUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__enableSwitchers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getActiveDistRangeForArena

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraAcceleration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraScrollMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getPivotPosition

- Kind: method
- Signature: (self, pivotHeight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getTransitionCamDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__readDynamicDistRangeData

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateCameraYaw

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateOscillator

- Kind: method
- Signature: (self, deltaTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getConfigsKey

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getMouseSensitivitySettingKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._handleSettingsChange

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._makeCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readBaseCfg

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readConfigs

- Kind: method
- Signature: (self, dataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readUserCfg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._updateSettingsFromServer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.aimingSystem

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyDistantImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyImpulse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.calcVisibleAreaRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.camera

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.create

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.disable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enableDynamicCamera

- Kind: method
- Signature: (enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamDistRange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamTransitionDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurSense

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurrentCamDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getDistRatio

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.isCameraDynamic

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.moveToPosition

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.reload

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.setMaxDist

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.teleport

- Kind: method
- Signature: (self, pos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.writeUserPreferences

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.TRANSITION_DIST_HYSTERESIS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector2, arg0: Vector2) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector2, arg0: Vector2) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector2, arg0: Vector2) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector2) -> Vector2


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector2) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector2) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector2, arg0: float) -> Vector2

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector2, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector2, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector2, arg0: Vector2) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector2, arg0: Vector2) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector2) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3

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

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.angle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.cross2D

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.dot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistSqrTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistTo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.getVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

getVector(self: Math.Vector3) -> Vector3


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isReference

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isZero

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

isZero(self: Math.Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.length

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.lengthSquared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.list

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.normalise

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

normalise(self: Math.Vector3) -> None


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.pitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.scale

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.set

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setPitchYaw

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setVector

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

setVector(self: Math.Vector3, arg0: Vector3) -> bool


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.signedAngle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.tuple

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.


Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.x

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.y

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.yaw

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.z

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._CAM_YAW_ROUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_DistRangeSetting(minArenaSize, distRange, scrollMultiplier, acceleration, gameplayID, requiresPoiType)

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "acceleration", 
    "distRange", 
    "gameplayID", 
    "minArenaSize", 
    "requiresPoiType", 
    "scrollMultiplier"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _DistRangeSetting object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _DistRangeSetting object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.acceleration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.distRange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.gameplayID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.minArenaSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.requiresPoiType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.scrollMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting"
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.createOscillatorFromSection

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.decimal_round

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.getCameraAsSettingsHolder

- Kind: function
- Signature: (settingsDataSec)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.getWorldRayAndPoint

- Kind: function
- Signature: (x, y)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.readFloat

- Kind: function
- Signature: (dataSec, name, minVal, maxVal, defaultVal)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### AvatarInputHandler.DynamicCameras.StrategicCamera.readVec2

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

- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._getValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._readUserSection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings._setValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearCache (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.clearVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.completeVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.convert (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getFilterDefaults (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotificationDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getSettingsDefault (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isCleanPC (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.rebindKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setCounters (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFavorites (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setFilter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNewbieHints (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setNotifications (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSessionSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setSettings (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setUIFlag (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CONTROLS — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.delayCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer.stopCallback (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig._CameraDynamicConfig__readReasonProjection (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.adjustImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig.readImpulsesConfig (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraDynamicConfig — INHERITS → __builtin__.dict (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.isEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcherCollection — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__clearTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__setTimeout (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher._CameraSwitcher__switchFromDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.clear (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getDistLimitationForSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.getSwitchParams (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher.needToSwitch (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraSwitcher — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._applyMouseSensitivityFromAccount (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._reloadConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.getUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings.setUserConfigValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._baseCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._cfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings._userCfg (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.CameraWithSettings — INHERITS → AvatarInputHandler.cameras.ICamera (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__getActualDefaultVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended._FovExtended__setHorizontalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.calculateVerticalFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.clampFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.getFovAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.instance (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.refreshFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.resetFov (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByAbsoluteValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.setFovByMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.actualDefaultVerticalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.enabled (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended.horizontalFov (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.FovExtended — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.ImpulseReason — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.getCurrentValue (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.moveTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setIsEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.setTime (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.start (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.stop (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SPGScrollSmoother — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.overrideCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystemRemote — INHERITS → BigWorld.StrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.clampMinimalAimingRadius (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.getCamYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.handleMovement (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.setParallaxModeEnabled (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateTargetPos (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem.updateYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicAimingSystem — INHERITS → BigWorld.BaseStrategicAimingSystem (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__applyNoiseImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcAimOffset (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__calcSmoothingPivotDelta (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__cameraUpdate (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__enableSwitchers (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getActiveDistRangeForArena (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraAcceleration (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getCameraScrollMultiplier (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getPivotPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__getTransitionCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__readDynamicDistRangeData (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateCameraYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._StrategicCamera__updateOscillator (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getConfigsKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._getMouseSensitivitySettingKey (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._handleSettingsChange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._makeCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readBaseCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readConfigs (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._readUserCfg (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera._updateSettingsFromServer (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyDistantImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.applyImpulse (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.calcVisibleAreaRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.create (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.destroy (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.disable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enable (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.enableDynamicCamera (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamDistRange (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCamTransitionDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurSense (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getCurrentCamDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.getDistRatio (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.isCameraDynamic (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.moveToPosition (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.reload (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.setMaxDist (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.teleport (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.update (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.writeUserPreferences (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.aimingSystem (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera.camera (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — INHERITS → AvatarInputHandler.DynamicCameras.CameraWithSettings (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.StrategicCamera — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchToPlaces — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.SwitchTypes — INHERITS → enum.Enum (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector2 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.angle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.cross2D (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.distTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.dot (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistSqrTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.flatDistTo (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.getVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isZero (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.list (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.normalise (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.scale (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.set (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setPitchYaw (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.setVector (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.signedAngle (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.tuple (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.isReference (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.length (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.lengthSquared (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.pitch (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.x (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.y (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.yaw (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3.z (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera.Vector3 — INHERITS → pybind11_builtins.pybind11_object (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._asdict (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._make (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_METHOD → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting._replace (Runtime class dictionary)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.acceleration (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.distRange (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.gameplayID (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.minArenaSize (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.requiresPoiType (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — DECLARES_PROPERTY → AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting.scrollMultiplier (Runtime property descriptor)
- AvatarInputHandler.DynamicCameras.StrategicCamera._DistRangeSetting — INHERITS → __builtin__.tuple (Runtime class __bases__)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → AvatarInputHandler.cameras (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → BattleReplay (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → BigWorld (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → Math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → Settings (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → constants (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → math (Runtime module namespace reference)
- AvatarInputHandler.DynamicCameras.StrategicCamera — IMPORTS → math_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:38Z | runtime_introspection | Read-only REPL inventory: 255 symbols and 255 relationships.
