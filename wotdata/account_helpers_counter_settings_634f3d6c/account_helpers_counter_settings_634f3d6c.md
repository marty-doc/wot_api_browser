# account_helpers.counter_settings runtime API

- Module: account_helpers.counter_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:41Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### account_helpers.counter_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "IAnonymizerController", 
    "ICommendationsController", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IVehiclePostProgressionController", 
    "NEW_SETTINGS_COUNTER", 
    "_NEW_SETTING_COUNTER_VISIBILITY_VALIDATORS", 
    "_countNewSettingsItems", 
    "_filterSettings", 
    "_getSettingsFromStorage", 
    "_getTabData", 
    "_packCounter", 
    "_setSettingsToStorage", 
    "_tryGrouping", 
    "absolute_import", 
    "dependency", 
    "dropCounters", 
    "getCountNewSettings", 
    "getNewSettings", 
    "invalidateSettings", 
    "isNewSettingCounterVisible", 
    "settings_constants", 
    "viewitems", 
    "viewvalues"
  ]
}

### account_helpers.counter_settings.AccountSettings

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

### account_helpers.counter_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.AccountSettings"
}

### account_helpers.counter_settings.IAnonymizerController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "isAnonymized", 
    "isEnabled", 
    "isInBattle", 
    "isRestricted", 
    "onStateChanged", 
    "setAnonymized"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### account_helpers.counter_settings.IAnonymizerController.isAnonymized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

### account_helpers.counter_settings.IAnonymizerController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

### account_helpers.counter_settings.IAnonymizerController.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

### account_helpers.counter_settings.IAnonymizerController.isRestricted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

### account_helpers.counter_settings.IAnonymizerController.setAnonymized

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IAnonymizerController"
}

### account_helpers.counter_settings.ICommendationsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### account_helpers.counter_settings.ICommendationsController.isCommendationsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ICommendationsController"
}

### account_helpers.counter_settings.ICommendationsController.isLiveTagsEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ICommendationsController"
}

### account_helpers.counter_settings.ILimitedUIController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### account_helpers.counter_settings.ILimitedUIController.completeAllRules

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.completeAllRulesByTypes

- Kind: method
- Signature: (self, ruleTypes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.completeRule

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.configVersion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.isEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.isInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.isRuleCompleted

- Kind: method
- Signature: (self, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.isUserSettingsMayShow

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.startObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.startObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.stopObserve

- Kind: method
- Signature: (self, ruleID, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.stopObserves

- Kind: method
- Signature: (self, ruleIDs, handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILimitedUIController.version

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILimitedUIController"
}

### account_helpers.counter_settings.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.counter_settings.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.ILobbyContext"
}

### account_helpers.counter_settings.IVehiclePostProgressionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getInvalidProgressions", 
    "getSettings", 
    "isDisabledFor", 
    "isEnabled", 
    "isExistsFor", 
    "isSwitchSetupFeatureEnabled", 
    "processVehExtData"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### account_helpers.counter_settings.IVehiclePostProgressionController.getInvalidProgressions

- Kind: method
- Signature: (self, diff, existingIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

### account_helpers.counter_settings.IVehiclePostProgressionController.getSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

### account_helpers.counter_settings.IVehiclePostProgressionController.isDisabledFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

### account_helpers.counter_settings.IVehiclePostProgressionController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

### account_helpers.counter_settings.IVehiclePostProgressionController.isExistsFor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

### account_helpers.counter_settings.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

### account_helpers.counter_settings.IVehiclePostProgressionController.processVehExtData

- Kind: method
- Signature: (self, vehType, extData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.counter_settings.IVehiclePostProgressionController"
}

### account_helpers.counter_settings.NEW_SETTINGS_COUNTER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### account_helpers.counter_settings._countNewSettingsItems

- Kind: function
- Signature: (dictItem, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings._filterSettings

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings._getSettingsFromStorage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings._getTabData

- Kind: function
- Signature: (formatedData, searchTabID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings._packCounter

- Kind: function
- Signature: (tabData, state, subTabID, controlID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings._setSettingsToStorage

- Kind: function
- Signature: (value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings._tryGrouping

- Kind: function
- Signature: (controlID, grouping)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings.dropCounters

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings.getCountNewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings.getNewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings.invalidateSettings

- Kind: function
- Signature: (tabName, subTabName, controlIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings.isNewSettingCounterVisible

- Kind: function
- Signature: (settingKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### account_helpers.counter_settings.viewvalues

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

- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._getValue (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._readSection (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._readUserSection (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings._setValue (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.clearCache (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.convert (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getCounters (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getFavorites (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getFilter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getManualData (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getNotifications (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.rebindKey (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setCounters (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setFavorites (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setFilter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setManualData (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setNotifications (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setSettings (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — DECLARES_METHOD → account_helpers.counter_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- account_helpers.counter_settings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.counter_settings.IAnonymizerController — DECLARES_METHOD → account_helpers.counter_settings.IAnonymizerController.setAnonymized (Runtime class dictionary)
- account_helpers.counter_settings.IAnonymizerController — DECLARES_PROPERTY → account_helpers.counter_settings.IAnonymizerController.isAnonymized (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController — DECLARES_PROPERTY → account_helpers.counter_settings.IAnonymizerController.isEnabled (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController — DECLARES_PROPERTY → account_helpers.counter_settings.IAnonymizerController.isInBattle (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController — DECLARES_PROPERTY → account_helpers.counter_settings.IAnonymizerController.isRestricted (Runtime property descriptor)
- account_helpers.counter_settings.IAnonymizerController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings.ICommendationsController — DECLARES_PROPERTY → account_helpers.counter_settings.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- account_helpers.counter_settings.ICommendationsController — DECLARES_PROPERTY → account_helpers.counter_settings.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- account_helpers.counter_settings.ICommendationsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.completeAllRules (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.completeRule (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.startObserve (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.startObserves (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.stopObserve (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_METHOD → account_helpers.counter_settings.ILimitedUIController.stopObserves (Runtime class dictionary)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_PROPERTY → account_helpers.counter_settings.ILimitedUIController.configVersion (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_PROPERTY → account_helpers.counter_settings.ILimitedUIController.isEnabled (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_PROPERTY → account_helpers.counter_settings.ILimitedUIController.isInited (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_PROPERTY → account_helpers.counter_settings.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController — DECLARES_PROPERTY → account_helpers.counter_settings.ILimitedUIController.version (Runtime property descriptor)
- account_helpers.counter_settings.ILimitedUIController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.clear (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getBattlesCount (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getCredentials (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getGuiCtx (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getPeripheryName (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getRegionCode (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.getServerSettings (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.isAccountComplete (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.setAccountComplete (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.setCredentials (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.setServerSettings (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.update (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_METHOD → account_helpers.counter_settings.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- account_helpers.counter_settings.ILobbyContext — DECLARES_PROPERTY → account_helpers.counter_settings.ILobbyContext.collectUiStats (Runtime property descriptor)
- account_helpers.counter_settings.ILobbyContext — DECLARES_PROPERTY → account_helpers.counter_settings.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- account_helpers.counter_settings.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.counter_settings.IVehiclePostProgressionController — DECLARES_METHOD → account_helpers.counter_settings.IVehiclePostProgressionController.getInvalidProgressions (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController — DECLARES_METHOD → account_helpers.counter_settings.IVehiclePostProgressionController.getSettings (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController — DECLARES_METHOD → account_helpers.counter_settings.IVehiclePostProgressionController.isDisabledFor (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController — DECLARES_METHOD → account_helpers.counter_settings.IVehiclePostProgressionController.isEnabled (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController — DECLARES_METHOD → account_helpers.counter_settings.IVehiclePostProgressionController.isExistsFor (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController — DECLARES_METHOD → account_helpers.counter_settings.IVehiclePostProgressionController.isSwitchSetupFeatureEnabled (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController — DECLARES_METHOD → account_helpers.counter_settings.IVehiclePostProgressionController.processVehExtData (Runtime class dictionary)
- account_helpers.counter_settings.IVehiclePostProgressionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- account_helpers.counter_settings — IMPORTS → account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- account_helpers.counter_settings — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:05Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 123 relationships.
