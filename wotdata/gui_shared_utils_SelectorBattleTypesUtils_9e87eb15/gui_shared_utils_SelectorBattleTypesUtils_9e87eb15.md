# gui.shared.utils.SelectorBattleTypesUtils runtime API

- Module: gui.shared.utils.SelectorBattleTypesUtils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:48Z
- Symbols: 61
- Resources: 0

## Runtime symbols

### gui.shared.utils.SelectorBattleTypesUtils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AccountSettings", 
    "KNOWN_SELECTOR_BATTLES", 
    "absolute_import", 
    "isKnownBattleType", 
    "setBattleTypeAsKnown", 
    "setBattleTypeAsUnknown"
  ]
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings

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

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.SelectorBattleTypesUtils.AccountSettings"
}

### gui.shared.utils.SelectorBattleTypesUtils.KNOWN_SELECTOR_BATTLES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.utils.SelectorBattleTypesUtils.isKnownBattleType

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.SelectorBattleTypesUtils.setBattleTypeAsKnown

- Kind: function
- Signature: (bType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.utils.SelectorBattleTypesUtils.setBattleTypeAsUnknown

- Kind: function
- Signature: (bType)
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

- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._getValue (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readSection (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._readUserSection (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings._setValue (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearCache (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.convert (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getCounters (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFavorites (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualData (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getNotifications (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.rebindKey (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setCounters (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFavorites (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setFilter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualData (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setNotifications (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setSettings (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — DECLARES_METHOD → gui.shared.utils.SelectorBattleTypesUtils.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.shared.utils.SelectorBattleTypesUtils.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:48Z | runtime_introspection | Read-only REPL inventory: 61 symbols and 56 relationships.
