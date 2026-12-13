# gui.marathon.marathon_event runtime API

- Module: gui.marathon.marathon_event
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:27Z
- Symbols: 305
- Resources: 0

## Runtime symbols

### gui.marathon.marathon_event

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "AccountSettings", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "ItemPackEntry", 
    "MARATHON_REWARD_WAS_SHOWN_PREFIX", 
    "MARATHON_VIDEO_WAS_SHOWN_PREFIX", 
    "MarathonConfig", 
    "MarathonEvent", 
    "MarathonEventContainer", 
    "MarathonResourceManager", 
    "MarathonState", 
    "MarathonWarning", 
    "ONE_DAY", 
    "VIEW_ALIAS", 
    "VehiclesBonus", 
    "ZERO_TIME", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "constants", 
    "dependency", 
    "getVehicleCrewReward", 
    "logging", 
    "mergeBonuses", 
    "natsorted", 
    "partial", 
    "prbEntityProperty", 
    "showBrowserOverlayView", 
    "showMarathonReward", 
    "typing"
  ]
}

### gui.marathon.marathon_event.AccountSettings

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

### gui.marathon.marathon_event.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.AccountSettings"
}

### gui.marathon.marathon_event.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IEventsCache"
}

### gui.marathon.marathon_event.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.marathon.marathon_event.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

### gui.marathon.marathon_event.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

### gui.marathon.marathon_event.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

### gui.marathon.marathon_event.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

### gui.marathon.marathon_event.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

### gui.marathon.marathon_event.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

### gui.marathon.marathon_event.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.IItemsCache"
}

### gui.marathon.marathon_event.ILobbyContext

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

### gui.marathon.marathon_event.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ILobbyContext"
}

### gui.marathon.marathon_event.ItemPackEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ItemPackEntry(type, id, count, groupID, compensation, iconSource, title, description, extra)

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compensation", 
    "count", 
    "description", 
    "extra", 
    "groupID", 
    "iconSource", 
    "id", 
    "title", 
    "type"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.marathon.marathon_event.ItemPackEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ItemPackEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ItemPackEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.compensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.description

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.extra

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.iconSource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.title

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.ItemPackEntry.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.ItemPackEntry"
}

### gui.marathon.marathon_event.MARATHON_REWARD_WAS_SHOWN_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_event.MARATHON_VIDEO_WAS_SHOWN_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.marathon.marathon_event.MarathonConfig

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "EMPTY_PATH", 
    "FINISH_SALE_TIME", 
    "REWARD_STYLE_URL_IGB", 
    "REWARD_VEHICLE_URL", 
    "REWARD_VEHICLE_URL_IGB", 
    "URL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event.MarathonEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "_MarathonEvent__getHangarFlagHeaderIcon", 
    "_MarathonEvent__getHangarFlagStateIcon", 
    "_MarathonEvent__getProgress", 
    "_MarathonEvent__getRewardShownMarkKey", 
    "_MarathonEvent__getTooltip", 
    "_MarathonEvent__marathonFilterFunc", 
    "_MarathonEvent__rewardQuestsFilterFunc", 
    "_MarathonEvent__setScreenWasShown", 
    "_MarathonEvent__styleQuestFilterFunc", 
    "_eventsCache", 
    "_getQuestsWithRewards", 
    "_getRemainingRewards", 
    "_getUrl", 
    "_itemsCache", 
    "_lobbyContext", 
    "_packRewards", 
    "backBtnLabel", 
    "checkForWarnings", 
    "getClosestStatusUpdateTime", 
    "getExtraTimeToBuy", 
    "getFinishSaleTime", 
    "getHangarFlag", 
    "getMarathonDiscount", 
    "getMarathonFlagState", 
    "getMarathonPostProgress", 
    "getMarathonPostProgressionDiscount", 
    "getMarathonProgress", 
    "getMarathonQuests", 
    "getMarathonStyleUrlIgb", 
    "getMarathonVehicleUrl", 
    "getMarathonVehicleUrlIgb", 
    "getPreviewBuyBtnData", 
    "getQuestsData", 
    "getRewardsForQuestNumber", 
    "getState", 
    "getStyleQuestReward", 
    "getTokensData", 
    "getTooltipHeader", 
    "getUrl", 
    "getVehicleCrewReward", 
    "getVehiclePreviewTitleTooltip", 
    "hasIgbLink", 
    "icons", 
    "isAvailable", 
    "isEnabled", 
    "isPostRewardObtained", 
    "isRewardObtained", 
    "label", 
    "prbEntity", 
    "prefix", 
    "remainingPackedRewards", 
    "remainingRewards", 
    "rewardPostfix", 
    "setState", 
    "showFlagTooltipBottom", 
    "showRewardScreen", 
    "showRewardVideo", 
    "styleID", 
    "tabTooltip", 
    "tooltips", 
    "updateQuestsData", 
    "vehicle", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagStateIcon

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getRewardShownMarkKey

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__marathonFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__setScreenWasShown

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._MarathonEvent__styleQuestFilterFunc

- Kind: method
- Signature: (self, q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._getQuestsWithRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._getRemainingRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._getUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent._packRewards

- Kind: method
- Signature: (self, rewards)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.backBtnLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.checkForWarnings

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getClosestStatusUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getExtraTimeToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getFinishSaleTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonFlagState

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgressionDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonStyleUrlIgb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrlIgb

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getPreviewBuyBtnData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getQuestsData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getRewardsForQuestNumber

- Kind: method
- Signature: (self, questNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getStyleQuestReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getTokensData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getTooltipHeader

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getUrl

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getVehicleCrewReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.getVehiclePreviewTitleTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.hasIgbLink

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.icons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.isAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.isPostRewardObtained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.isRewardObtained

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.label

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.prefix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.remainingPackedRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.remainingRewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.rewardPostfix

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.setState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.showFlagTooltipBottom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.showRewardScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.showRewardVideo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.styleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.tabTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.tooltips

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.updateQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.vehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEvent.vehicleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_event.MarathonEvent"
}

### gui.marathon.marathon_event.MarathonEventContainer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "_override", 
    "getGroupStartFinishTime", 
    "getGroupTimeInterval", 
    "getQuestStartFinishTime", 
    "getQuestTimeInterval", 
    "getTimeFromGroupStart", 
    "setGroup", 
    "setPostRewardObtained", 
    "setQuest", 
    "setRewardObtained", 
    "setState", 
    "vehicleID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event.MarathonEventContainer._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer._override

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.getGroupStartFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.getGroupTimeInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.getQuestStartFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.getQuestTimeInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.getTimeFromGroupStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.setGroup

- Kind: method
- Signature: (self, groups)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.setPostRewardObtained

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.setQuest

- Kind: method
- Signature: (self, quests, currentStep)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.setRewardObtained

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonEventContainer.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonEventContainer"
}

### gui.marathon.marathon_event.MarathonResourceManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_getDateTimeText", 
    "_getIcons", 
    "_getIconsResource", 
    "_getLabelObject", 
    "_getResouce", 
    "_getTitleMakeTooltip", 
    "_getTooltipString", 
    "_getTooltips", 
    "_getVehiclePreviewBodyString", 
    "_initialize", 
    "getBuyBtnDisabledData", 
    "getBuyBtnDiscountData", 
    "getBuyBtnEnabledData", 
    "getEmptyTooltip", 
    "getExtraTimeToBuy", 
    "getHangarFlag", 
    "getHangarFlagTooltip", 
    "getTitleNotStartedTooltip", 
    "getTitleTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event.MarathonResourceManager._getDateTimeText

- Kind: method
- Signature: (self, timestamp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getIconsResource

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getLabelObject

- Kind: method
- Signature: (self, obj)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getResouce

- Kind: method
- Signature: (self, obj, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getTitleMakeTooltip

- Kind: method
- Signature: (self, tooltipBody, addInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getTooltipString

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._getVehiclePreviewBodyString

- Kind: method
- Signature: (self, attr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDisabledData

- Kind: method
- Signature: (self, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDiscountData

- Kind: method
- Signature: (self, discount, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnEnabledData

- Kind: method
- Signature: (self, hasIgbLink)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getEmptyTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getExtraTimeToBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getHangarFlag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getHangarFlagTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getTitleNotStartedTooltip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonResourceManager.getTitleTooltip

- Kind: method
- Signature: (self, finishSaleTime, discount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.MarathonResourceManager"
}

### gui.marathon.marathon_event.MarathonState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_STATE", 
    "ENABLED_STATE", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED", 
    "UNKNOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.marathon.marathon_event.MarathonWarning

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "NONE", 
    "WRONG_BATTLE_TYPE", 
    "WRONG_VEH_TYPE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.marathon.marathon_event.ONE_DAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.marathon.marathon_event.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.marathon.marathon_event.VehiclesBonus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "VEHICLES_BONUS", 
    "_VehiclesBonus__getCommonAwardsVOs", 
    "_VehiclesBonus__getVehicleVO", 
    "_getWrappedBonusList", 
    "checkIsCompensatedVehicle", 
    "compensation", 
    "format", 
    "formatValue", 
    "formattedList", 
    "getIcon", 
    "getIconLabel", 
    "getRentBattles", 
    "getRentCycle", 
    "getRentDays", 
    "getRentInfo", 
    "getRentSeason", 
    "getRentWins", 
    "getTmanRoleLevel", 
    "getTooltipIcon", 
    "getVehicles", 
    "getVehiclesCrewBonuses", 
    "isNonZeroCompensation", 
    "isRentVehicle", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

### gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getVehicleVO

- Kind: method
- Signature: (self, vehicle, vehicleInfo, iconGetter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus._getWrappedBonusList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.checkIsCompensatedVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.compensation

- Kind: method
- Signature: (self, vehicle, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.format

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.formatValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.formattedList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getIconLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getRentBattles

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getRentCycle

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getRentDays

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getRentInfo

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getRentSeason

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getRentWins

- Kind: method
- Signature: (vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getTmanRoleLevel

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getTooltipIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.getVehiclesCrewBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.isNonZeroCompensation

- Kind: method
- Signature: (cls, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.isRentVehicle

- Kind: method
- Signature: (self, vehInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.VehiclesBonus.wrapToItemsPack

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.marathon.marathon_event.VehiclesBonus"
}

### gui.marathon.marathon_event.ZERO_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.marathon.marathon_event._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.marathon.marathon_event.adisp_async

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.marathon.marathon_event.adisp_process

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.marathon.marathon_event.getVehicleCrewReward

- Kind: function
- Signature: (vehiclesReward)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.marathon.marathon_event.mergeBonuses

- Kind: function
- Signature: (bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.marathon.marathon_event.natsorted

- Kind: function
- Signature: (seq)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.marathon.marathon_event.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.marathon.marathon_event.prbEntityProperty

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.marathon.marathon_event.showBrowserOverlayView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.marathon.marathon_event.showMarathonReward

- Kind: function
- Signature: (vehicleCD, videoShownKey)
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

- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._getValue (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._readSection (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._readUserSection (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings._setValue (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.clearCache (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.convert (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getCounters (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getFavorites (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getFilter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getManualData (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getNotifications (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.rebindKey (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setCounters (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setFavorites (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setFilter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setManualData (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setNotifications (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setSettings (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — DECLARES_METHOD → gui.marathon.marathon_event.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.marathon.marathon_event.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.clear (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getActions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getCompensation (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getGroups (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getItemAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getRentAction (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.start (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.stop (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_METHOD → gui.marathon.marathon_event.IEventsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IEventsCache.isStarted (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IEventsCache.prefetcher (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IEventsCache.questsProgress (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IEventsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event.IItemsCache.fini (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event.IItemsCache.init (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache — DECLARES_METHOD → gui.marathon.marathon_event.IItemsCache.update (Runtime class dictionary)
- gui.marathon.marathon_event.IItemsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.marathon.marathon_event.IItemsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IItemsCache.items (Runtime property descriptor)
- gui.marathon.marathon_event.IItemsCache — DECLARES_PROPERTY → gui.marathon.marathon_event.IItemsCache.waitForSync (Runtime property descriptor)
- gui.marathon.marathon_event.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.clear (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.update (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_METHOD → gui.marathon.marathon_event.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_PROPERTY → gui.marathon.marathon_event.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.marathon.marathon_event.ILobbyContext — DECLARES_PROPERTY → gui.marathon.marathon_event.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.marathon.marathon_event.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_METHOD → gui.marathon.marathon_event.ItemPackEntry._asdict (Runtime class dictionary)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_METHOD → gui.marathon.marathon_event.ItemPackEntry._make (Runtime class dictionary)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_METHOD → gui.marathon.marathon_event.ItemPackEntry._replace (Runtime class dictionary)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.compensation (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.count (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.description (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.extra (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.groupID (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.iconSource (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.id (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.title (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — DECLARES_PROPERTY → gui.marathon.marathon_event.ItemPackEntry.type (Runtime property descriptor)
- gui.marathon.marathon_event.ItemPackEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonConfig — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer._initialize (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer._override (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.getGroupStartFinishTime (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.getGroupTimeInterval (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.getQuestStartFinishTime (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.getQuestTimeInterval (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.getTimeFromGroupStart (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.setGroup (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.setPostRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.setQuest (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.setRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEventContainer.setState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEventContainer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagHeaderIcon (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getHangarFlagStateIcon (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getProgress (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getRewardShownMarkKey (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__getTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__marathonFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__rewardQuestsFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__setScreenWasShown (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._MarathonEvent__styleQuestFilterFunc (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._getQuestsWithRewards (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._getRemainingRewards (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._getUrl (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent._packRewards (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.checkForWarnings (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getClosestStatusUpdateTime (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getFinishSaleTime (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonDiscount (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonFlagState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgress (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonPostProgressionDiscount (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonProgress (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonQuests (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonStyleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrl (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getMarathonVehicleUrlIgb (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getPreviewBuyBtnData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getRewardsForQuestNumber (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getStyleQuestReward (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getTokensData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getTooltipHeader (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getUrl (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getVehicleCrewReward (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.getVehiclePreviewTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.hasIgbLink (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.isAvailable (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.isEnabled (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.isPostRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.isRewardObtained (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.setState (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.showRewardScreen (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.showRewardVideo (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_METHOD → gui.marathon.marathon_event.MarathonEvent.updateQuestsData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.backBtnLabel (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.icons (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.label (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.prbEntity (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.prefix (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.remainingPackedRewards (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.remainingRewards (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.rewardPostfix (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.showFlagTooltipBottom (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.styleID (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.tabTooltip (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.tooltips (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.vehicle (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — DECLARES_PROPERTY → gui.marathon.marathon_event.MarathonEvent.vehicleID (Runtime property descriptor)
- gui.marathon.marathon_event.MarathonEvent — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getDateTimeText (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getIcons (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getIconsResource (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getLabelObject (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getResouce (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getTitleMakeTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getTooltipString (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getTooltips (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._getVehiclePreviewBodyString (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager._initialize (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDisabledData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnDiscountData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getBuyBtnEnabledData (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getEmptyTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getHangarFlagTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getTitleNotStartedTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — DECLARES_METHOD → gui.marathon.marathon_event.MarathonResourceManager.getTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_event.MarathonResourceManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonState — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_event.MarathonWarning — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_event.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus._VehiclesBonus__getVehicleVO (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.checkIsCompensatedVehicle (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.compensation (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.format (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.formatValue (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.formattedList (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getIcon (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getIconLabel (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getRentBattles (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getRentCycle (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getRentDays (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getRentInfo (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getRentSeason (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getRentWins (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getTmanRoleLevel (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getTooltipIcon (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getVehicles (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.getVehiclesCrewBonuses (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.isNonZeroCompensation (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.isRentVehicle (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — DECLARES_METHOD → gui.marathon.marathon_event.VehiclesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.marathon.marathon_event.VehiclesBonus — INHERITS → gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.marathon.marathon_event.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_event.prbEntityProperty — INHERITS → __builtin__.property (Runtime class __bases__)
- gui.marathon.marathon_event — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.marathon.marathon_event — IMPORTS → constants (Runtime module namespace reference)
- gui.marathon.marathon_event — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.marathon.marathon_event — IMPORTS → logging (Runtime module namespace reference)
- gui.marathon.marathon_event — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:27Z | runtime_introspection | Read-only REPL inventory: 305 symbols and 297 relationships.
