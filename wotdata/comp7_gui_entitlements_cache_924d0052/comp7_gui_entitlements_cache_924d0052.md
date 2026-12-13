# comp7.gui.entitlements_cache runtime API

- Module: comp7.gui.entitlements_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:15:30Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### comp7.gui.entitlements_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "AccountSettings", 
    "COMP7_ENTITLEMENTS", 
    "COMP7_ENTITLEMENTS_BALANCE", 
    "COMP7_ENTITLEMENTS_TIMESTAMP", 
    "CacheStatus", 
    "EntitlementsCache", 
    "EntitlementsRequester", 
    "Enum", 
    "Event", 
    "IComp7Controller", 
    "ONE_DAY", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "getServerUTCTime", 
    "logging", 
    "wg_async"
  ]
}

### comp7.gui.entitlements_cache.AccountSettings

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

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.AccountSettings"
}

### comp7.gui.entitlements_cache.COMP7_ENTITLEMENTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.entitlements_cache.COMP7_ENTITLEMENTS_BALANCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.entitlements_cache.COMP7_ENTITLEMENTS_TIMESTAMP

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7.gui.entitlements_cache.CacheStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "DATA_READY", 
    "ERROR", 
    "IDLE", 
    "PENDING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### comp7.gui.entitlements_cache.EntitlementsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_EntitlementsCache__clearCache", 
    "_EntitlementsCache__comp7Controller", 
    "_EntitlementsCache__getCacheConfig", 
    "_EntitlementsCache__getCacheEntitlements", 
    "_EntitlementsCache__getCacheTTL", 
    "_EntitlementsCache__getCacheTimestamp", 
    "_EntitlementsCache__getExpiryTime", 
    "_EntitlementsCache__getPlayerEntitlements", 
    "_EntitlementsCache__isExpired", 
    "_EntitlementsCache__setStatus", 
    "_EntitlementsCache__shouldBeUpdated", 
    "clear", 
    "getEntitlementCount", 
    "reset", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTTL

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTimestamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getPlayerEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__isExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__setStatus

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__shouldBeUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache.getEntitlementCount

- Kind: method
- Signature: (self, entitlementName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsCache"
}

### comp7.gui.entitlements_cache.EntitlementsRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_EntitlementsRequester__findRequest", 
    "_EntitlementsRequester__onRequestDone", 
    "clear", 
    "requestByCodes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__findRequest

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

### comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__onRequestDone

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

### comp7.gui.entitlements_cache.EntitlementsRequester.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

### comp7.gui.entitlements_cache.EntitlementsRequester.requestByCodes

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.EntitlementsRequester"
}

### comp7.gui.entitlements_cache.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7.gui.entitlements_cache.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.Enum"
}

### comp7.gui.entitlements_cache.IComp7Controller

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7.gui.entitlements_cache.IComp7Controller.activityPoints

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.banDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.bans

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.battleModifiers

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getActualSeasonNumber

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getCurrentSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getEquipmentStartLevel

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getMaxAvailableSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getMaxRankNumberForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getPlatoonMaxRankRestriction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getPlatoonRankRestriction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getPoiEquipmentOverrides

- Kind: method
- Signature: (self, poiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getPreannouncedSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getRanksConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getRatingForSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getReceivedSeasonPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipment

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentKey

- Kind: method
- Signature: (self, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentOverrides

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getStatsSeasonsKeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getViewData

- Kind: method
- Signature: (self, viewAlias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.getYearlyRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.hasActiveSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.hasEnoughReadyToFightVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.hasPlayableVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isBanned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isBattleModifiersAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isEliteForSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isFrozen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isInPreannounceState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isModePrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isOffline

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationCalculationRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationPassedInSeason

- Kind: method
- Signature: (self, seasonNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationResultsProcessing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isQualificationSquadAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isSuperSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isTrainingEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.isVehicleBanEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.leaderboard

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.preannounceSeasonId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.progression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.qualificationState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.rating

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.remainingOfferTokensNotifications

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.subModes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.tryToShowSeasonStatistics

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.updateEntitlementsCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.vehicleCopiesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7.gui.entitlements_cache.IComp7Controller"
}

### comp7.gui.entitlements_cache.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### comp7.gui.entitlements_cache._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### comp7.gui.entitlements_cache.await_callback

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.entitlements_cache.getServerUTCTime

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7.gui.entitlements_cache.wg_async

- Kind: function
- Signature: (func)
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

- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._getValue (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._readSection (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._readUserSection (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings._setValue (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.clearCache (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.clearVersionedRules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.completeVersionedRules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.convert (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getBattleHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getCounters (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getFavorites (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getFilter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getFilterDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getFilterDefaults (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getManualData (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getNewbieHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getNotificationDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getNotifications (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getSettingsDefault (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getUIFlag (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.isCleanPC (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.rebindKey (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setBattleHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setCounters (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setFavorites (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setFilter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setManualData (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setNewbieHints (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setNotifications (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setSessionSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setSettings (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setUIFlag (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — DECLARES_METHOD → comp7.gui.entitlements_cache.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- comp7.gui.entitlements_cache.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.CacheStatus — INHERITS → enum.Enum (Runtime class __bases__)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__clearCache (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheConfig (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheEntitlements (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTTL (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getCacheTimestamp (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getExpiryTime (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__getPlayerEntitlements (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__isExpired (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__setStatus (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache._EntitlementsCache__shouldBeUpdated (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache.clear (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache.getEntitlementCount (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache.reset (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsCache.update (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.EntitlementsRequester — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__findRequest (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsRequester — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsRequester._EntitlementsRequester__onRequestDone (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsRequester — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsRequester.clear (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsRequester — DECLARES_METHOD → comp7.gui.entitlements_cache.EntitlementsRequester.requestByCodes (Runtime class dictionary)
- comp7.gui.entitlements_cache.EntitlementsRequester — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.Enum — DECLARES_METHOD → comp7.gui.entitlements_cache.Enum._convert (Runtime class dictionary)
- comp7.gui.entitlements_cache.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_METHOD → comp7.gui.entitlements_cache.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — DECLARES_PROPERTY → comp7.gui.entitlements_cache.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.entitlements_cache.IComp7Controller — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.entitlements_cache.IComp7Controller — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.entitlements_cache — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.entitlements_cache — IMPORTS → Event (Runtime module namespace reference)
- comp7.gui.entitlements_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- comp7.gui.entitlements_cache — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:39Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 144 relationships.
