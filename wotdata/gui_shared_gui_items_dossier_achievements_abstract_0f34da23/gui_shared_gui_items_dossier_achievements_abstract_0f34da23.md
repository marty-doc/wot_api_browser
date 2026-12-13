# gui.shared.gui_items.dossier.achievements.abstract runtime API

- Module: gui.shared.gui_items.dossier.achievements.abstract
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:06Z
- Symbols: 199
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.dossier.achievements.abstract

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "ClassProgressAchievement", 
    "Deprecated", 
    "DeprecatedAchievement", 
    "DeprecatedClassAchievement", 
    "HistoricalAchievement", 
    "IEventsCache", 
    "NationSpecificAchievement", 
    "NoProgressBar", 
    "Quest", 
    "QuestAchievement", 
    "RareAchievement", 
    "RegularAchievement", 
    "RegularExtAchievement", 
    "SeriesAchievement", 
    "SimpleProgressAchievement", 
    "StageAchievement", 
    "_HasVehiclesList", 
    "absolute_import", 
    "achievementHasVehiclesList", 
    "class_progress", 
    "dependency", 
    "getCompletedPersonalMissionsCount", 
    "historical", 
    "isRareAchievement", 
    "isSeriesAchievement", 
    "mixins", 
    "nation_specific", 
    "rare", 
    "regular", 
    "regular_ext", 
    "series", 
    "simple_progress", 
    "stage", 
    "viewvalues"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "MIN_LVL", 
    "NO_LVL", 
    "_currentProgressValue", 
    "_getUserNameCtx", 
    "_readCurrentProgressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "getI18nValue", 
    "getIconName", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getUserName", 
    "getValue", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._getUserNameCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._readCurrentProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.Deprecated

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.Deprecated.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.Deprecated"
}

### gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.DeprecatedClassAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar", 
    "gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_LIST_NAME", 
    "_getVehiclesDescrsList"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated", 
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList", 
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache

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

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.IEventsCache"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_LIST_NAME", 
    "_NATIONAL_VEHICLES", 
    "_compare", 
    "_getAllSuitableVehicles", 
    "_getDoneStatus", 
    "_nationID", 
    "_readLevelUpTotalValue", 
    "_readValue", 
    "getNationID", 
    "getVehiclesListTitle", 
    "makeFullName"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._getAllSuitableVehicles

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement.getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement.makeFullName

- Kind: method
- Signature: (cls, name, nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_readLevelUpTotalValue", 
    "_readLevelUpValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar"
}

### gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar"
}

### gui.shared.gui_items.dossier.achievements.abstract.Quest

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "checkIsValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.Quest.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.Quest"
}

### gui.shared.gui_items.dossier.achievements.abstract.QuestAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest", 
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "SHOW_COUNTER", 
    "_rareID", 
    "_readValue", 
    "_requestImageID", 
    "canDisplayAchievement", 
    "checkIsInDossier", 
    "checkIsValid", 
    "getIconName", 
    "getIcons", 
    "getRareID", 
    "getRecordName", 
    "getUserCondition", 
    "getUserDescription", 
    "getUserHeroInfo", 
    "getUserName", 
    "hasCounter", 
    "isAvailableInQuest", 
    "rareAchievesCache", 
    "requestBigImageID", 
    "requestBigImagePath", 
    "requestImageID", 
    "requestImagePath"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement._requestImageID

- Kind: method
- Signature: (self, imgType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, rareID, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getRareID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestBigImageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestBigImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestImageID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestImagePath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RareAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "ICON_DEFAULT", 
    "ICON_PATH_180X180", 
    "ICON_PATH_32X32", 
    "ICON_PATH_67X71", 
    "ICON_PATH_95X85", 
    "ICON_TYPE", 
    "_RegularAchievement__getPredefinedValue", 
    "_block", 
    "_compare", 
    "_getActualName", 
    "_getDoneStatus", 
    "_isDone", 
    "_isInDossier", 
    "_isValid", 
    "_lvlUpTotalValue", 
    "_lvlUpValue", 
    "_name", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readValue", 
    "_value", 
    "canDisplayAchievement", 
    "checkIsInDossier", 
    "checkIsValid", 
    "getBigIcon", 
    "getBlock", 
    "getHugeIcon", 
    "getI18nValue", 
    "getIcon32x32", 
    "getIconName", 
    "getIcons", 
    "getLevelUpTotalValue", 
    "getLevelUpValue", 
    "getName", 
    "getNextLevelInfo", 
    "getNotificationInfo", 
    "getProgressValue", 
    "getRecordName", 
    "getResourceName", 
    "getSection", 
    "getShowCondSeparator", 
    "getSmallIcon", 
    "getType", 
    "getUserCondition", 
    "getUserDescription", 
    "getUserHeroInfo", 
    "getUserName", 
    "getUserWebDescription", 
    "getValue", 
    "getWeight", 
    "hasCounter", 
    "hasProgress", 
    "hasRibbon", 
    "isActive", 
    "isApproachable", 
    "isAvailableInQuest", 
    "isDone", 
    "isHidden", 
    "isInDossier", 
    "isValid", 
    "tryGetBigIcon", 
    "tryGetMediumIcon", 
    "tryGetSmallIcon"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._RegularAchievement__getPredefinedValue

- Kind: method
- Signature: (self, getter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._getDoneStatus

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.canDisplayAchievement

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.checkIsInDossier

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getBigIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getHugeIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getIcon32x32

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getIcons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getLevelUpTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getLevelUpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getNextLevelInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getNotificationInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getRecordName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getResourceName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getShowCondSeparator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getSmallIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserCondition

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserHeroInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserWebDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getWeight

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.hasCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.hasRibbon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isApproachable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isAvailableInQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isDone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isHidden

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isInDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isValid

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.tryGetBigIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.tryGetMediumIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.tryGetSmallIcon

- Kind: method
- Signature: (self, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "USER_DESCR_TEMPLATE", 
    "USER_DESCR_WEB_TEMPLATE", 
    "_getConditionText", 
    "_getExtDescription", 
    "_getExtValues", 
    "_getStandardDescription", 
    "_getStandardValues", 
    "_getTranslatedText", 
    "getUserDescription", 
    "getUserWebDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getConditionText

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getExtDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getExtValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getStandardDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getStandardValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getTranslatedText

- Kind: method
- Signature: (self, translationRef)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement.getUserDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement.getUserWebDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_getCounterRecordNames", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readValue", 
    "getI18nValue", 
    "getMaxSeriesInfo"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._getCounterRecordNames

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._readValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement.getI18nValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement.getMaxSeriesInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_progressValue", 
    "_readLevelUpTotalValue", 
    "_readLevelUpValue", 
    "_readProgressValue", 
    "getProgressValue", 
    "hasProgress", 
    "isInNear"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement._readLevelUpTotalValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement._readLevelUpValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement._readProgressValue

- Kind: method
- Signature: (self, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement.getProgressValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement.hasProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement.isInNear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.StageAchievement

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getActualName", 
    "checkIsValid", 
    "getType"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract.StageAchievement._getActualName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.StageAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.StageAchievement.checkIsValid

- Kind: method
- Signature: (cls, block, name, dossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.StageAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract.StageAchievement.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract.StageAchievement"
}

### gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "VehicleData", 
    "_LIST_NAME", 
    "_getVehiclesDescrsList", 
    "_sortKey", 
    "getVehiclesData", 
    "getVehiclesListTitle", 
    "hasVehiclesList", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList._getVehiclesDescrsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList._sortKey

- Kind: method
- Signature: (cls, v)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList.getVehiclesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList.getVehiclesListTitle

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList.hasVehiclesList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList"
}

### gui.shared.gui_items.dossier.achievements.abstract.achievementHasVehiclesList

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.abstract.getCompletedPersonalMissionsCount

- Kind: function
- Signature: (branch, classifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.abstract.isRareAchievement

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.abstract.isSeriesAchievement

- Kind: function
- Signature: (achievement)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.gui_items.dossier.achievements.abstract.viewvalues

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

- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._getUserNameCtx (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._readCurrentProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.ClassProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.DeprecatedAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.DeprecatedClassAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.class_progress.ClassProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.DeprecatedClassAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.DeprecatedClassAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.NoProgressBar.NoProgressBar (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.Deprecated — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.Deprecated.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.Deprecated — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Deprecated.Deprecated (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.HasVehicleList.HasVehiclesList (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.HistoricalAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.clear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.fini (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.init (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.start (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.stop (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.update (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — DECLARES_PROPERTY → gui.shared.gui_items.dossier.achievements.abstract.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.gui_items.dossier.achievements.abstract.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._getAllSuitableVehicles (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement.getNationID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement.makeFullName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NationSpecificAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress.SimpleProgressAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.NoProgressBar — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.QuestAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.mixins.Quest.Quest (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.QuestAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.Quest — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.Quest.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.Quest — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement._requestImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getRareID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestBigImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestBigImagePath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestImageID (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RareAchievement.requestImagePath (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RareAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._RegularAchievement__getPredefinedValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._compare (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._getDoneStatus (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.canDisplayAchievement (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.checkIsInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getBlock (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getHugeIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getIcon32x32 (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getIconName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getIcons (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getNextLevelInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getNotificationInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getRecordName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getResourceName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getSection (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getShowCondSeparator (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserCondition (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserHeroInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.getWeight (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.hasCounter (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.hasRibbon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isActive (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isApproachable (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isAvailableInQuest (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isDone (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isHidden (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isInDossier (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.isValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.tryGetBigIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.tryGetMediumIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement.tryGetSmallIcon (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularAchievement — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getConditionText (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getExtDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getExtValues (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getStandardDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getStandardValues (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement._getTranslatedText (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement.getUserDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement.getUserWebDescription (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.RegularExtAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._getCounterRecordNames (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement._readValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement.getI18nValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement.getMaxSeriesInfo (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SeriesAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement._readLevelUpTotalValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement._readLevelUpValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement._readProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement.getProgressValue (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement.hasProgress (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement.isInNear (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.SimpleProgressAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract.StageAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.StageAchievement._getActualName (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.StageAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.StageAchievement.checkIsValid (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.StageAchievement — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract.StageAchievement.getType (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract.StageAchievement — INHERITS → gui.shared.gui_items.dossier.achievements.abstract.regular.RegularAchievement (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList._getVehiclesDescrsList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList._sortKey (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList.getVehiclesData (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList.getVehiclesListTitle (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList — DECLARES_METHOD → gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList.hasVehiclesList (Runtime class dictionary)
- gui.shared.gui_items.dossier.achievements.abstract._HasVehiclesList — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.class_progress (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.historical (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.mixins (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.nation_specific (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.rare (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.regular (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.regular_ext (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.series (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.simple_progress (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → gui.shared.gui_items.dossier.achievements.abstract.stage (Runtime module namespace reference)
- gui.shared.gui_items.dossier.achievements.abstract — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:06Z | runtime_introspection | Read-only REPL inventory: 199 symbols and 210 relationships.
