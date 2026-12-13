# GrinchAccountSettings runtime API

- Module: GrinchAccountSettings
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:59Z
- Symbols: 63
- Resources: 0

## Runtime symbols

### GrinchAccountSettings

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "BANNER_SEEN", 
    "_GRINCH_KEY", 
    "absolute_import", 
    "getSettings", 
    "isBannerSeen", 
    "setBannerSeen", 
    "setSettings"
  ]
}

### GrinchAccountSettings.AccountSettings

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

### GrinchAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchAccountSettings.AccountSettings"
}

### GrinchAccountSettings.BANNER_SEEN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchAccountSettings._GRINCH_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchAccountSettings.getSettings

- Kind: function
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchAccountSettings.isBannerSeen

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchAccountSettings.setBannerSeen

- Kind: function
- Signature: (seen=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchAccountSettings.setSettings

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

- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._getValue (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._readSection (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings._setValue (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearCache (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.convert (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getCounters (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFilter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getManualData (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setCounters (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setFilter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setManualData (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setSessionSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setSettings (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — DECLARES_METHOD → GrinchAccountSettings.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchAccountSettings.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:29Z | runtime_introspection | Read-only REPL inventory: 63 symbols and 56 relationships.
