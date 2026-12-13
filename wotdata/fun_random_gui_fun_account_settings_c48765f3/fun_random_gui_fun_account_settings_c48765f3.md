# fun_random.gui.fun_account_settings runtime API

- Module: fun_random.gui.fun_account_settings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:41:09Z
- Symbols: 71
- Resources: 0

## Runtime symbols

### fun_random.gui.fun_account_settings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "ACCOUNT_SUBMODE_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "AccountSettingsConstants", 
    "FunAccountSettings", 
    "FunSubModeAccountSettings", 
    "KEY_SETTINGS", 
    "TYPE_CHECKING", 
    "absolute_import", 
    "copy", 
    "setSubModeDefaultSettings"
  ]
}

### fun_random.gui.fun_account_settings.AccountSettings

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

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.AccountSettings"
}

### fun_random.gui.fun_account_settings.AccountSettingsConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_ACCOUNT_SETTINGS", 
    "FUN_RANDOM_INFO_PAGE_SHOWN", 
    "FUN_RANDOM_SEEN_TRIGGERS_COMPLETION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.fun_account_settings.FunAccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getSettings", 
    "_setSettings", 
    "getIsTriggerCompletionSeen", 
    "setIsTriggerCompletionSeen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.fun_account_settings.FunAccountSettings._getSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

### fun_random.gui.fun_account_settings.FunAccountSettings._setSettings

- Kind: method
- Signature: (settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

### fun_random.gui.fun_account_settings.FunAccountSettings.getIsTriggerCompletionSeen

- Kind: method
- Signature: (cls, triggerID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

### fun_random.gui.fun_account_settings.FunAccountSettings.setIsTriggerCompletionSeen

- Kind: method
- Signature: (cls, triggerID, isSeen)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunAccountSettings"
}

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "getSettings", 
    "isInfoPageShown", 
    "setInfoPageShown", 
    "setSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.getSettings

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.isInfoPageShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setInfoPageShown

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

### fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setSettings

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.fun_account_settings.FunSubModeAccountSettings"
}

### fun_random.gui.fun_account_settings.KEY_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.fun_account_settings.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### fun_random.gui.fun_account_settings.setSubModeDefaultSettings

- Kind: function
- Signature: (subModeKey)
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

- fun_random.gui.fun_account_settings.AccountSettingsConstants — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._getValue (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._readSection (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._readUserSection (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings._setValue (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.clearCache (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.convert (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getBattleHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getCounters (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getFavorites (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getFilter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getFilterDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getManualData (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getNewbieHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getNotifications (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getUIFlag (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.isCleanPC (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.rebindKey (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setBattleHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setCounters (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setFavorites (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setFilter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setManualData (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setNewbieHints (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setNotifications (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setSessionSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setUIFlag (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- fun_random.gui.fun_account_settings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_account_settings.FunAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunAccountSettings._getSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunAccountSettings._setSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunAccountSettings.getIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunAccountSettings.setIsTriggerCompletionSeen (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunAccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunSubModeAccountSettings.getSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunSubModeAccountSettings.isInfoPageShown (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setInfoPageShown (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings — DECLARES_METHOD → fun_random.gui.fun_account_settings.FunSubModeAccountSettings.setSettings (Runtime class dictionary)
- fun_random.gui.fun_account_settings.FunSubModeAccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.fun_account_settings — IMPORTS → copy (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:09Z | runtime_introspection | Read-only REPL inventory: 71 symbols and 68 relationships.
