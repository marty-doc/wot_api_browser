# GrinchProgressionPersonality runtime API

- Module: GrinchProgressionPersonality
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:31Z
- Symbols: 66
- Resources: 0

## Runtime symbols

### GrinchProgressionPersonality

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACCOUNT_DEFAULT_SETTINGS", 
    "AccountSettings", 
    "BATTLE_PROGRESS_CATEGORY", 
    "KEY_SETTINGS", 
    "absolute_import", 
    "addBattleProgressCategory", 
    "extendAccountSettings", 
    "fini", 
    "init", 
    "initProgression", 
    "preInit", 
    "start"
  ]
}

### GrinchProgressionPersonality.AccountSettings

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

### GrinchProgressionPersonality.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "GrinchProgressionPersonality.AccountSettings"
}

### GrinchProgressionPersonality.BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "WR_RANDOM_QUESTS", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

### GrinchProgressionPersonality.KEY_SETTINGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### GrinchProgressionPersonality.addBattleProgressCategory

- Kind: function
- Signature: (extBattleProgressCategory, personality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchProgressionPersonality.extendAccountSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchProgressionPersonality.fini

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchProgressionPersonality.init

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchProgressionPersonality.initProgression

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchProgressionPersonality.preInit

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### GrinchProgressionPersonality.start

- Kind: function
- Signature: ()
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

- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._getValue (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._readSection (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._readUserSection (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings._setValue (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.clearCache (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.clearVersionedRules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.completeVersionedRules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.convert (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getBattleHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getCounters (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getFavorites (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getFilter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getFilterDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getFilterDefaults (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getManualData (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getNewbieHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getNotificationDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getNotifications (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getSettingsDefault (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getUIFlag (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.isCleanPC (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.rebindKey (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setBattleHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setCounters (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setFavorites (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setFilter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setManualData (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setNewbieHints (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setNotifications (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setSessionSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setSettings (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setUIFlag (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — DECLARES_METHOD → GrinchProgressionPersonality.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- GrinchProgressionPersonality.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- GrinchProgressionPersonality.BATTLE_PROGRESS_CATEGORY — INHERITS → constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- GrinchProgressionPersonality.BATTLE_PROGRESS_CATEGORY — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:31Z | runtime_introspection | Read-only REPL inventory: 66 symbols and 58 relationships.
