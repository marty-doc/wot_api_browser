# gui.easy_tank_equip.easy_tank_equip_helpers runtime API

- Module: gui.easy_tank_equip.easy_tank_equip_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:53Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### gui.easy_tank_equip.easy_tank_equip_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "EasyTankEquip", 
    "IEasyTankEquipController", 
    "dependency", 
    "getEasyTankEquipSetting", 
    "isAvailableForVehicle", 
    "setEasyTankEquipSetting", 
    "typing"
  ]
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings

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

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.EasyTankEquip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "CONSUMABLES_CARD_PRESET_SLOTS_ORDER", 
    "CONSUMABLES_CARD_SELECTED_PRESET_INDEX", 
    "EASY_TANK_EQUIP_SETTINGS", 
    "SHELLS_CARD_SELECTED_PRESET_INDEX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.config

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.getLoadoutByVehicleID

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController"
}

### gui.easy_tank_equip.easy_tank_equip_helpers.getEasyTankEquipSetting

- Kind: function
- Signature: (settingName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.easy_tank_equip.easy_tank_equip_helpers.isAvailableForVehicle

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.easy_tank_equip.easy_tank_equip_helpers.setEasyTankEquipSetting

- Kind: function
- Signature: (settingName, settingValue)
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

- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._getValue (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readSection (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._readUserSection (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings._setValue (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearCache (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.convert (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getCounters (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFavorites (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualData (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getNotifications (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.rebindKey (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setCounters (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFavorites (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setFilter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualData (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setNotifications (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setSettings (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.easy_tank_equip.easy_tank_equip_helpers.EasyTankEquip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController — DECLARES_METHOD → gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController — DECLARES_PROPERTY → gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController.config (Runtime property descriptor)
- gui.easy_tank_equip.easy_tank_equip_helpers.IEasyTankEquipController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.easy_tank_equip.easy_tank_equip_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.easy_tank_equip.easy_tank_equip_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:45:20Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 62 relationships.
