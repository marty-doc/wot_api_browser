# GrinchProgressionAccountSettings runtime API

- Module: GrinchProgressionAccountSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:02Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### GrinchProgressionAccountSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "CLAIMABLE_REWARDS_SEEN_COUNT", 
    "IS_FIRST_ENTRY", 
    "POINTS_SEEN_COUNT", 
    "PREVIOUS_POINTS_COUNT", 
    "PREVIOUS_TOTAL_POINTS_COUNT", 
    "_GRINCH_PROGRESSION_KEY", 
    "absolute_import", 
    "getSettings", 
    "setSettings"
  ]
}

### GrinchProgressionAccountSettings.AccountSettings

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

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionAccountSettings.AccountSettings"
}

### GrinchProgressionAccountSettings.CLAIMABLE_REWARDS_SEEN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchProgressionAccountSettings.IS_FIRST_ENTRY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchProgressionAccountSettings.POINTS_SEEN_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchProgressionAccountSettings.PREVIOUS_POINTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchProgressionAccountSettings.PREVIOUS_TOTAL_POINTS_COUNT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchProgressionAccountSettings._GRINCH_PROGRESSION_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchProgressionAccountSettings.getSettings

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchProgressionAccountSettings.setSettings

- Kind: function
- Signature: (name, value)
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

- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._getValue (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._readSection (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings._setValue (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.clearCache (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.convert (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getCounters (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getFilter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getManualData (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setCounters (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setFilter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setManualData (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setSessionSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setSettings (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — DECLARES_METHOD → GrinchProgressionAccountSettings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionAccountSettings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:31Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 56 relationships.
