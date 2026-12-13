# gui.server_events.recruit_helper runtime API

- Module: gui.server_events.recruit_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:58Z
- Symbols: 354
- Resources: 0

## Runtime symbols

### gui.server_events.recruit_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 58, 
  "attribute_names": [
    "AccountSettings", 
    "CustomCrew", 
    "EMPTY_STRING", 
    "ENDLESS_TOKEN_TIME", 
    "IEventsCache", 
    "INDICES", 
    "MAX_SKILL_LEVEL", 
    "NONE_INDEX", 
    "NationNames", 
    "PERSONAL_MISSIONS", 
    "QUESTS", 
    "R", 
    "RECRUITS_NOTIFICATIONS", 
    "RecruitGroupID", 
    "RecruitSourceID", 
    "SoftException", 
    "TOOLTIPS", 
    "Tankman", 
    "TankmanDescr", 
    "_BASE_NAME", 
    "_BaseRecruitInfo", 
    "_INCREASE_LIMIT_LOGIN", 
    "_NEW_SKILL", 
    "_QuestRecruitInfo", 
    "_TANKMAN_ICON", 
    "_TANKMAN_NAME", 
    "_TANKWOMAN_ICON", 
    "_TANKWOMAN_LEARNT_SKILLS", 
    "_TANKWOMAN_ROLE_LEVEL", 
    "_TokenRecruitInfo", 
    "_getRecruitInfoFromQuest", 
    "_getRecruitInfoFromToken", 
    "_ms", 
    "backport", 
    "dependency", 
    "findFirst", 
    "first", 
    "getAllRecruitsInfo", 
    "getNewRecruits", 
    "getNewRecruitsCounter", 
    "getRecruitIDs", 
    "getRecruitInfo", 
    "getSourceIdFromQuest", 
    "getTankmanRewardQuests", 
    "removeRecruitForVisit", 
    "replaceHyphenToUnderscore", 
    "setNewRecruitVisited", 
    "skills_constants", 
    "tankmen", 
    "typing", 
    "updateNegative", 
    "vehicles"
  ]
}

### gui.server_events.recruit_helper.AccountSettings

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

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.AccountSettings"
}

### gui.server_events.recruit_helper.CustomCrew

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "OFFSPRING", 
    "SABATON", 
    "TAG_MAP", 
    "WITCHES", 
    "YHA", 
    "getCrewName", 
    "getTankmanCrewName", 
    "hasTagInTankmen"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.recruit_helper.CustomCrew.getCrewName

- Kind: method
- Signature: (nationID, groupID, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.CustomCrew"
}

### gui.server_events.recruit_helper.CustomCrew.getTankmanCrewName

- Kind: method
- Signature: (tankmanDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.CustomCrew"
}

### gui.server_events.recruit_helper.CustomCrew.hasTagInTankmen

- Kind: method
- Signature: (tankmanDescr, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.CustomCrew"
}

### gui.server_events.recruit_helper.EMPTY_STRING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.recruit_helper.ENDLESS_TOKEN_TIME

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.long"
}

### gui.server_events.recruit_helper.IEventsCache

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

### gui.server_events.recruit_helper.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.IEventsCache"
}

### gui.server_events.recruit_helper.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.recruit_helper.NONE_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.recruit_helper.PERSONAL_MISSIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 264, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE",

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

### gui.server_events.recruit_helper.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.PERSONAL_MISSIONS"
}

### gui.server_events.recruit_helper.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### gui.server_events.recruit_helper.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

### gui.server_events.recruit_helper.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

### gui.server_events.recruit_helper.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

### gui.server_events.recruit_helper.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

### gui.server_events.recruit_helper.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.QUESTS"
}

### gui.server_events.recruit_helper.RECRUITS_NOTIFICATIONS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.recruit_helper.RecruitGroupID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "WOMEN1"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.recruit_helper.RecruitSourceID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "BUFFON", 
    "COMMANDER_MARINA", 
    "COMMANDER_PATRICK", 
    "EVENTS", 
    "LOOTBOX", 
    "TANKWOMAN", 
    "TWITCH_0", 
    "TWITCH_1", 
    "TWITCH_10", 
    "TWITCH_11", 
    "TWITCH_12", 
    "TWITCH_13", 
    "TWITCH_14", 
    "TWITCH_15", 
    "TWITCH_16", 
    "TWITCH_17", 
    "TWITCH_18", 
    "TWITCH_19", 
    "TWITCH_2", 
    "TWITCH_20", 
    "TWITCH_21", 
    "TWITCH_22", 
    "TWITCH_23", 
    "TWITCH_24", 
    "TWITCH_25", 
    "TWITCH_26", 
    "TWITCH_27", 
    "TWITCH_28", 
    "TWITCH_29", 
    "TWITCH_3", 
    "TWITCH_30", 
    "TWITCH_31", 
    "TWITCH_32", 
    "TWITCH_33", 
    "TWITCH_34", 
    "TWITCH_35", 
    "TWITCH_36", 
    "TWITCH_37", 
    "TWITCH_38", 
    "TWITCH_39", 
    "TWITCH_4", 
    "TWITCH_40", 
    "TWITCH_41", 
    "TWITCH_42", 
    "TWITCH_43", 
    "TWITCH_44", 
    "TWITCH_45", 
    "TWITCH_46", 
    "TWITCH_47", 
    "TWITCH_48", 
    "TWITCH_49", 
    "TWITCH_5", 
    "TWITCH_50", 
    "TWITCH_6", 
    "TWITCH_7", 
    "TWITCH_8", 
    "TWITCH_9", 
    "TWITCH_GIRL", 
    "TWITCH_GUY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.recruit_helper.SoftException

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

### gui.server_events.recruit_helper.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.server_events.recruit_helper.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TOOLTIPS"
}

### gui.server_events.recruit_helper.TankmanDescr

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 93, 
  "attribute_names": [
    "_TankmanDescr__findAffordableLevel", 
    "_TankmanDescr__initBonusSkillLevels", 
    "_TankmanDescr__initFromCompactDescr", 
    "_TankmanDescr__levelUpLastSkill", 
    "_TankmanDescr__paramsOnVehicle", 
    "_TankmanDescr__readSkills", 
    "_updateRank", 
    "addSkill", 
    "addXP", 
    "bonusSkills", 
    "bonusSkillsLevels", 
    "checkCrewRestrictionsByVehicleTags", 
    "checkRestrictionsByVehicleTags", 
    "checkSkillsRestrictionsByVehicleTags", 
    "dropIrrelevantSkills", 
    "dropSkill", 
    "dropSkills", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "freeSkills", 
    "freeXP", 
    "getActiveBonusSkills", 
    "getActiveSkills", 
    "getActiveSkillsMask", 
    "getBattleXpGainFactor", 
    "getBonusSkillsForRole", 
    "getFullSkillsCount", 
    "getNewBonusSkillsCount", 
    "getNewSkillsCount", 
    "getPassport", 
    "getPossibleBonusSkills", 
    "getResidualXpForNextSkillLevel", 
    "getRestrictions", 
    "getRoleBonusSkills", 
    "getSkillLevelFromXp", 
    "getSkillsCountFromXp", 
    "getSkillsMask", 
    "getTotalSkillsProgress", 
    "getTotalSkillsProgressPercent", 
    "getXpCostForSkillsLevels", 
    "gid", 
    "group", 
    "hasMaxEfficiency", 
    "hasSkills", 
    "irrelevantSkills", 
    "isFreeDropSkills", 
    "isFreeSkillCompletionRequiped", 
    "isMaxSkillXp", 
    "isMaxedXp", 
    "isOwnVehicleOrPremium", 
    "isRestorable", 
    "isUnique", 
    "kpi", 
    "lastSkillLevel", 
    "lastSkillNumber", 
    "lastSkillSeqNumber", 
    "levelUpXpCost", 
    "makeCompactDescr", 
    "maxSkillsCount", 
    "nativeRoles", 
    "needEfficiencyXP", 
    "needXpForMaxSkills", 
    "needXpForVeteran", 
    "newFreeSkillsCount", 
    "replaceFreeSkill", 
    "replacePassport", 
    "respecialize", 
    "roleID", 
    "roleLevel", 
    "selectedBonusSkillsCount", 
    "selectedFreeSkills", 
    "selectedFreeSkillsCount", 
    "selectedSkills", 
    "selectedSkillsCount", 
    "skillLevel", 
    "skillLevels", 
    "skillUpXpCost", 
    "skills", 
    "skillsEfficiency", 
    "totalBonusSkills", 
    "totalMajorSkills", 
    "totalXP", 
    "truncateXP", 
    "validatePassport", 
    "validateSkill", 
    "validateSkillEquipment", 
    "validateSkillUtilization", 
    "vehicleTypeCompDescr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__findAffordableLevel

- Kind: method
- Signature: (self, currentLevel, skillNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, battleOnly)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__levelUpLastSkill

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__paramsOnVehicle

- Kind: method
- Signature: (self, vehicleType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__readSkills

- Kind: method
- Signature: (self, cd, numSkills)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr._updateRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.addSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.addXP

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.checkRestrictionsByVehicleTags

- Kind: method
- Signature: (self, restrictionType, errorMessage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.dropIrrelevantSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.dropSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.dropSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.freeXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getActiveBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getActiveSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getActiveSkillsMask

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getBattleXpGainFactor

- Kind: method
- Signature: (self, vehicleType, commanderTutorXpBonusFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getBonusSkillsForRole

- Kind: method
- Signature: (self, roleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getFullSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getNewBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getNewSkillsCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getPassport

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getPossibleBonusSkills

- Kind: method
- Signature: (self, bonusRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getResidualXpForNextSkillLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getRoleBonusSkills

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getSkillLevelFromXp

- Kind: method
- Signature: (skillsNum, availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getSkillsCountFromXp

- Kind: method
- Signature: (availableXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getSkillsMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgressPercent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.getXpCostForSkillsLevels

- Kind: method
- Signature: (lastSkillLevel, lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.gid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.group

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.hasMaxEfficiency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.hasSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.irrelevantSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.isFreeDropSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.isFreeSkillCompletionRequiped

- Kind: method
- Signature: (self, curUtilization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.isMaxSkillXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.isMaxedXp

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.isOwnVehicleOrPremium

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.kpi

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.lastSkillLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.lastSkillNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.lastSkillSeqNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.levelUpXpCost

- Kind: method
- Signature: (fromSkillLevel, skillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.makeCompactDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.nativeRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.needEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.needXpForMaxSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.needXpForVeteran

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.replaceFreeSkill

- Kind: method
- Signature: (self, oldSkillName, newSkillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.replacePassport

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.respecialize

- Kind: method
- Signature: (self, newVehicleTypeID, newSkillsEfficiency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.roleID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.selectedBonusSkillsCount

- Kind: method
- Signature: (self, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.selectedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.selectedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.skillLevel

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.skillLevels

- Kind: method
- Signature: (self, activeRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.skillUpXpCost

- Kind: method
- Signature: (lastSkillSeqNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.totalBonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.totalMajorSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.totalXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.truncateXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.validatePassport

- Kind: method
- Signature: (self, isPremium, isFemale, fnGroupID, firstNameID, lnGroupID, lastNameID, iGroupID, iconID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.validateSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.validateSkillEquipment

- Kind: method
- Signature: (self, vehDescr, idxInCrew, equipment)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.validateSkillUtilization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper.TankmanDescr.vehicleTypeCompDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper.TankmanDescr"
}

### gui.server_events.recruit_helper._BASE_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.recruit_helper._BaseRecruitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 63, 
  "attribute_names": [
    "_BaseRecruitInfo__makeFakeDescriptor", 
    "_crewCustomName", 
    "_expiryTime", 
    "_firstName", 
    "_freeSkills", 
    "_freeXP", 
    "_getCrewCustomName", 
    "_getDefaultNation", 
    "_getFreeSkillsForDescr", 
    "_getNationGroup", 
    "_getSkillsForDescr", 
    "_group", 
    "_hasNewSkill", 
    "_icon", 
    "_isFemale", 
    "_isPremium", 
    "_lastName", 
    "_lastSkillLevel", 
    "_learntSkills", 
    "_nations", 
    "_recruitID", 
    "_roleLevel", 
    "_roles", 
    "_sourceID", 
    "defaultNation", 
    "defaultRole", 
    "getAllKnownSkills", 
    "getBarracksIcon", 
    "getBigIcon", 
    "getCrewCustomName", 
    "getDescription", 
    "getDynIconName", 
    "getEarnedSkills", 
    "getEventName", 
    "getExpiryTime", 
    "getExpiryTimeStamp", 
    "getFakeTankman", 
    "getFakeTankmanInVehicle", 
    "getFirstName", 
    "getFreeSkills", 
    "getFreeXP", 
    "getFullUserName", 
    "getGroupName", 
    "getIsPremium", 
    "getLabel", 
    "getLastName", 
    "getLastSkillLevel", 
    "getNations", 
    "getNewSkillCount", 
    "getRankID", 
    "getRecruitID", 
    "getRoleLevel", 
    "getRoles", 
    "getSmallIcon", 
    "getSourceID", 
    "getSpecialIcon", 
    "getSpecialVoiceTag", 
    "isFemale"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.recruit_helper._BaseRecruitInfo._BaseRecruitInfo__makeFakeDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo._getCrewCustomName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo._getDefaultNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo._getFreeSkillsForDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo._getNationGroup

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo._getSkillsForDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.defaultNation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.defaultRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getAllKnownSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getBarracksIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getCrewCustomName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getDynIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getEarnedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTimeStamp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankmanInVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getFirstName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getFreeSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getFreeXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getFullUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getGroupName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getIsPremium

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getLastName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getLastSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getNewSkillCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getRankID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getRecruitID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getRoleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getSourceID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialVoiceTag

- Kind: method
- Signature: (self, specialSoundCtrl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._BaseRecruitInfo.isFemale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._BaseRecruitInfo"
}

### gui.server_events.recruit_helper._INCREASE_LIMIT_LOGIN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.recruit_helper._NEW_SKILL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.recruit_helper._QuestRecruitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_QuestRecruitInfo__operationName", 
    "_getFreeSkillsForDescr", 
    "getDescription", 
    "getEventName", 
    "getHowToGetInfo", 
    "getLabel", 
    "getNewSkillCount"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._BaseRecruitInfo"
  ]
}

### gui.server_events.recruit_helper._QuestRecruitInfo._getFreeSkillsForDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

### gui.server_events.recruit_helper._QuestRecruitInfo.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

### gui.server_events.recruit_helper._QuestRecruitInfo.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

### gui.server_events.recruit_helper._QuestRecruitInfo.getHowToGetInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

### gui.server_events.recruit_helper._QuestRecruitInfo.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

### gui.server_events.recruit_helper._QuestRecruitInfo.getNewSkillCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._QuestRecruitInfo"
}

### gui.server_events.recruit_helper._TANKMAN_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.recruit_helper._TANKMAN_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.recruit_helper._TANKWOMAN_ICON

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.server_events.recruit_helper._TANKWOMAN_ROLE_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.server_events.recruit_helper._TokenRecruitInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_TokenRecruitInfo__freeSkills", 
    "_TokenRecruitInfo__parseTankmanData", 
    "_getCrewCustomName", 
    "_getFreeSkillsForDescr", 
    "_getSkillsForDescr", 
    "getDescription", 
    "getEventName", 
    "getFullUserNameByNation", 
    "getHowToGetInfo", 
    "getIconByNation", 
    "getLabel"
  ], 
  "bases": [
    "gui.server_events.recruit_helper._BaseRecruitInfo"
  ]
}

### gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo.getEventName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation

- Kind: method
- Signature: (self, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._TokenRecruitInfo.getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.recruit_helper._TokenRecruitInfo"
}

### gui.server_events.recruit_helper._getRecruitInfoFromQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper._getRecruitInfoFromToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.getAllRecruitsInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.getNewRecruits

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.getNewRecruitsCounter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.getRecruitIDs

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.getRecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.getSourceIdFromQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.getTankmanRewardQuests

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.removeRecruitForVisit

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.replaceHyphenToUnderscore

- Kind: function
- Signature: (text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.setNewRecruitVisited

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.recruit_helper.updateNegative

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

- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._getValue (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._readSection (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._readUserSection (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings._setValue (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.clearCache (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.convert (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getCounters (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getFavorites (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getFilter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getManualData (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getNotifications (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.rebindKey (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setCounters (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setFavorites (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setFilter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setManualData (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setNotifications (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setSettings (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — DECLARES_METHOD → gui.server_events.recruit_helper.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.server_events.recruit_helper.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.CustomCrew — DECLARES_METHOD → gui.server_events.recruit_helper.CustomCrew.getCrewName (Runtime class dictionary)
- gui.server_events.recruit_helper.CustomCrew — DECLARES_METHOD → gui.server_events.recruit_helper.CustomCrew.getTankmanCrewName (Runtime class dictionary)
- gui.server_events.recruit_helper.CustomCrew — DECLARES_METHOD → gui.server_events.recruit_helper.CustomCrew.hasTagInTankmen (Runtime class dictionary)
- gui.server_events.recruit_helper.CustomCrew — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.init (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.start (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_METHOD → gui.server_events.recruit_helper.IEventsCache.update (Runtime class dictionary)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_PROPERTY → gui.server_events.recruit_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_PROPERTY → gui.server_events.recruit_helper.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_PROPERTY → gui.server_events.recruit_helper.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_PROPERTY → gui.server_events.recruit_helper.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache — DECLARES_PROPERTY → gui.server_events.recruit_helper.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.recruit_helper.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.recruit_helper.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.recruit_helper.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.recruit_helper.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS — DECLARES_METHOD → gui.server_events.recruit_helper.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.server_events.recruit_helper.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.QUESTS — DECLARES_METHOD → gui.server_events.recruit_helper.QUESTS.getActionDescription (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS — DECLARES_METHOD → gui.server_events.recruit_helper.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS — DECLARES_METHOD → gui.server_events.recruit_helper.QUESTS.getBonusName (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS — DECLARES_METHOD → gui.server_events.recruit_helper.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS — DECLARES_METHOD → gui.server_events.recruit_helper.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.server_events.recruit_helper.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.RecruitGroupID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.RecruitSourceID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.level (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — DECLARES_METHOD → gui.server_events.recruit_helper.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.server_events.recruit_helper.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__findAffordableLevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initBonusSkillLevels (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__initFromCompactDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__levelUpLastSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__paramsOnVehicle (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr._TankmanDescr__readSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr._updateRank (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.addSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.addXP (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.checkCrewRestrictionsByVehicleTags (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.checkRestrictionsByVehicleTags (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.checkSkillsRestrictionsByVehicleTags (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.dropIrrelevantSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.dropSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.dropSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getActiveBonusSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getActiveSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getActiveSkillsMask (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getBattleXpGainFactor (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getBonusSkillsForRole (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getFullSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getNewBonusSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getNewSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getPassport (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getPossibleBonusSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getResidualXpForNextSkillLevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getRestrictions (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getRoleBonusSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getSkillLevelFromXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getSkillsCountFromXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getSkillsMask (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgress (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getTotalSkillsProgressPercent (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.getXpCostForSkillsLevels (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.hasMaxEfficiency (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.hasSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.isFreeDropSkills (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.isFreeSkillCompletionRequiped (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.isMaxSkillXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.isMaxedXp (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.isOwnVehicleOrPremium (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.isRestorable (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.levelUpXpCost (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.makeCompactDescr (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.replaceFreeSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.replacePassport (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.respecialize (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.selectedBonusSkillsCount (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.skillLevel (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.skillLevels (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.skillUpXpCost (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.totalXP (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.truncateXP (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.validatePassport (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.validateSkill (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.validateSkillEquipment (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_METHOD → gui.server_events.recruit_helper.TankmanDescr.validateSkillUtilization (Runtime class dictionary)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.bonusSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.bonusSkillsLevels (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.earnedSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.earnedSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.freeSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.freeXP (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.gid (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.group (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.irrelevantSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.isUnique (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.kpi (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.lastSkillLevel (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.lastSkillNumber (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.lastSkillSeqNumber (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.maxSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.nativeRoles (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.needEfficiencyXP (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.needXpForMaxSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.needXpForVeteran (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.newFreeSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.roleID (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.roleLevel (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.selectedFreeSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.selectedSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.selectedSkillsCount (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.skills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.skillsEfficiency (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.totalBonusSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.totalMajorSkills (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — DECLARES_PROPERTY → gui.server_events.recruit_helper.TankmanDescr.vehicleTypeCompDescr (Runtime property descriptor)
- gui.server_events.recruit_helper.TankmanDescr — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo._BaseRecruitInfo__makeFakeDescriptor (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo._getCrewCustomName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo._getDefaultNation (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo._getNationGroup (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo._getSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getAllKnownSkills (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getBarracksIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getBigIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getCrewCustomName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getDescription (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getDynIconName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getEarnedSkills (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getEventName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTime (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getExpiryTimeStamp (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankman (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getFakeTankmanInVehicle (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getFirstName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getFreeSkills (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getFreeXP (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getFullUserName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getGroupName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getIsPremium (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getLabel (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getLastName (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getLastSkillLevel (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getNations (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getNewSkillCount (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getRankID (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getRecruitID (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getRoleLevel (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getRoles (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getSmallIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getSourceID (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialIcon (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.getSpecialVoiceTag (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._BaseRecruitInfo.isFemale (Runtime class dictionary)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_PROPERTY → gui.server_events.recruit_helper._BaseRecruitInfo.defaultNation (Runtime property descriptor)
- gui.server_events.recruit_helper._BaseRecruitInfo — DECLARES_PROPERTY → gui.server_events.recruit_helper._BaseRecruitInfo.defaultRole (Runtime property descriptor)
- gui.server_events.recruit_helper._BaseRecruitInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.recruit_helper._QuestRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._QuestRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._QuestRecruitInfo.getDescription (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._QuestRecruitInfo.getEventName (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._QuestRecruitInfo.getHowToGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._QuestRecruitInfo.getLabel (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._QuestRecruitInfo.getNewSkillCount (Runtime class dictionary)
- gui.server_events.recruit_helper._QuestRecruitInfo — INHERITS → gui.server_events.recruit_helper._BaseRecruitInfo (Runtime class __bases__)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo._TokenRecruitInfo__parseTankmanData (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo._getCrewCustomName (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo._getFreeSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo._getSkillsForDescr (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo.getDescription (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo.getEventName (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo.getFullUserNameByNation (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo.getHowToGetInfo (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo.getIconByNation (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — DECLARES_METHOD → gui.server_events.recruit_helper._TokenRecruitInfo.getLabel (Runtime class dictionary)
- gui.server_events.recruit_helper._TokenRecruitInfo — INHERITS → gui.server_events.recruit_helper._BaseRecruitInfo (Runtime class __bases__)
- gui.server_events.recruit_helper — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.server_events.recruit_helper — IMPORTS → gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.server_events.recruit_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.server_events.recruit_helper — IMPORTS → items.components.skills_constants (Runtime module namespace reference)
- gui.server_events.recruit_helper — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.server_events.recruit_helper — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.server_events.recruit_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:58Z | runtime_introspection | Read-only REPL inventory: 354 symbols and 332 relationships.
