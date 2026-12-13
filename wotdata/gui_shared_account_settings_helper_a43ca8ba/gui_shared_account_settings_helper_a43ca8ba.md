# gui.shared.account_settings_helper runtime API

- Module: gui.shared.account_settings_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:59Z
- Symbols: 91
- Resources: 0

## Runtime symbols

### gui.shared.account_settings_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "AccountSettings", 
    "AccountSettingsHelper", 
    "CONST_CONTAINER", 
    "GUI_START_BEHAVIOR", 
    "ISettingsCore", 
    "WelcomeScreen", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.shared.account_settings_helper.AccountSettings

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

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettings"
}

### gui.shared.account_settings_helper.AccountSettingsHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "isWelcomeScreenShown", 
    "settingsCore", 
    "welcomeScreenShown"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.account_settings_helper.AccountSettingsHelper.isWelcomeScreenShown

- Kind: method
- Signature: (cls, screen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettingsHelper"
}

### gui.shared.account_settings_helper.AccountSettingsHelper.welcomeScreenShown

- Kind: method
- Signature: (cls, screen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.AccountSettingsHelper"
}

### gui.shared.account_settings_helper.CONST_CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.account_settings_helper.CONST_CONTAINER.ALL

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

### gui.shared.account_settings_helper.CONST_CONTAINER._CONST_CONTAINER__doInit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

### gui.shared.account_settings_helper.CONST_CONTAINER.getIterator

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

### gui.shared.account_settings_helper.CONST_CONTAINER.getKeyByValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

### gui.shared.account_settings_helper.CONST_CONTAINER.hasKey

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

### gui.shared.account_settings_helper.CONST_CONTAINER.hasValue

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.CONST_CONTAINER"
}

### gui.shared.account_settings_helper.GUI_START_BEHAVIOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.account_settings_helper.ISettingsCore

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

### gui.shared.account_settings_helper.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.account_settings_helper.ISettingsCore"
}

### gui.shared.account_settings_helper.WelcomeScreen

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CREW_NPS_WELCOME"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.account_settings_helper.AccountSettingsHelper — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettingsHelper.isWelcomeScreenShown (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettingsHelper — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettingsHelper.welcomeScreenShown (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettingsHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.convert (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — DECLARES_METHOD → gui.shared.account_settings_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.account_settings_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.CONST_CONTAINER — DECLARES_METHOD → gui.shared.account_settings_helper.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER — DECLARES_METHOD → gui.shared.account_settings_helper.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER — DECLARES_METHOD → gui.shared.account_settings_helper.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER — DECLARES_METHOD → gui.shared.account_settings_helper.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER — DECLARES_METHOD → gui.shared.account_settings_helper.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER — DECLARES_METHOD → gui.shared.account_settings_helper.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.shared.account_settings_helper.CONST_CONTAINER — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.applySetting (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.applySettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.clear (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.fini (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.getSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.init (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.packSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_METHOD → gui.shared.account_settings_helper.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_PROPERTY → gui.shared.account_settings_helper.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_PROPERTY → gui.shared.account_settings_helper.ISettingsCore.isReady (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_PROPERTY → gui.shared.account_settings_helper.ISettingsCore.options (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_PROPERTY → gui.shared.account_settings_helper.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore — DECLARES_PROPERTY → gui.shared.account_settings_helper.ISettingsCore.storages (Runtime property descriptor)
- gui.shared.account_settings_helper.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.account_settings_helper.WelcomeScreen — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.account_settings_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:59Z | runtime_introspection | Read-only REPL inventory: 91 symbols and 90 relationships.
