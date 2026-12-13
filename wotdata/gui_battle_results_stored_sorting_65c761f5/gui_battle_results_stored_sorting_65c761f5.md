# gui.battle_results.stored_sorting runtime API

- Module: gui.battle_results.stored_sorting
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:26Z
- Symbols: 65
- Resources: 0

## Runtime symbols

### gui.battle_results.stored_sorting

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AccountSettings", 
    "STATS_REGULAR_SORTING", 
    "SoftException", 
    "_DEFAULT_SORTING_KEY", 
    "collectBattleResultsStatsSorting", 
    "readStatsSorting", 
    "registerBattleResultsStatsSorting", 
    "typing", 
    "writeStatsSorting"
  ]
}

### gui.battle_results.stored_sorting.ARENA_BONUS_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.battle_results.stored_sorting.AccountSettings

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

### gui.battle_results.stored_sorting.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.stored_sorting.AccountSettings"
}

### gui.battle_results.stored_sorting.STATS_REGULAR_SORTING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.stored_sorting.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.battle_results.stored_sorting._DEFAULT_SORTING_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.battle_results.stored_sorting.collectBattleResultsStatsSorting

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.stored_sorting.readStatsSorting

- Kind: function
- Signature: (key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.stored_sorting.registerBattleResultsStatsSorting

- Kind: function
- Signature: (bonusType, sortingKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.stored_sorting.writeStatsSorting

- Kind: function
- Signature: (bonusType, iconType, sortDirection)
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

- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._getValue (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._readSection (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._readUserSection (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings._setValue (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.clearCache (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.convert (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getCounters (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getFavorites (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getFilter (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getManualData (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getNotifications (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.rebindKey (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setCounters (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setFavorites (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setFilter (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setManualData (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setNotifications (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setSettings (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — DECLARES_METHOD → gui.battle_results.stored_sorting.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.battle_results.stored_sorting.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.stored_sorting.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.battle_results.stored_sorting — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:26Z | runtime_introspection | Read-only REPL inventory: 65 symbols and 58 relationships.
