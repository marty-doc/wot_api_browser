# gui.battle_results.progress.progress_helpers runtime API

- Module: gui.battle_results.progress.progress_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:44:14Z
- Symbols: 156
- Resources: 0

## Runtime symbols

### gui.battle_results.progress.progress_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "BigWorld", 
    "DogTagProgress", 
    "IBattleResultsService", 
    "IEventsCache", 
    "ILobbyContext", 
    "MAX_GRADE_ID", 
    "PM_BRANCH", 
    "PrestigeProgress", 
    "componentConfigAdapter", 
    "createDogTagInfo", 
    "createPrestigeInfo", 
    "deepcopy", 
    "dependency", 
    "first", 
    "getCurrentGrade", 
    "getCurrentProgress", 
    "getDogTagsProgress", 
    "getPrestigeProgress", 
    "getReceivedTokensInfo", 
    "hasVehiclePrestige", 
    "isPMOperationAndMissionEnabled", 
    "isQuestCompleted", 
    "mapGradeIDToUI", 
    "namedtuple", 
    "packQuestProgressData", 
    "prestigePointsToXP", 
    "typing"
  ]
}

### gui.battle_results.progress.progress_helpers.DogTagProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

DogTagProgress(componentId, compGrade, dogTagType, unlockType)

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "compGrade", 
    "componentId", 
    "dogTagType", 
    "unlockType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.progress.progress_helpers.DogTagProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

### gui.battle_results.progress.progress_helpers.DogTagProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new DogTagProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

### gui.battle_results.progress.progress_helpers.DogTagProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new DogTagProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

### gui.battle_results.progress.progress_helpers.DogTagProgress.compGrade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

### gui.battle_results.progress.progress_helpers.DogTagProgress.componentId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

### gui.battle_results.progress.progress_helpers.DogTagProgress.dogTagType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

### gui.battle_results.progress.progress_helpers.DogTagProgress.unlockType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.DogTagProgress"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IBattleResultsService"
}

### gui.battle_results.progress.progress_helpers.IEventsCache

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

### gui.battle_results.progress.progress_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.IEventsCache"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext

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

### gui.battle_results.progress.progress_helpers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.ILobbyContext"
}

### gui.battle_results.progress.progress_helpers.MAX_GRADE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.progress.progress_helpers.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrestigeProgress(vehCD, oldGradeType, currentGradeType, oldGrade, currentGrade, oldLvl, newLvl, currentXP, currentNextLvlXP, oldXP, oldNextLvlXP, gainedXP)

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentGrade", 
    "currentGradeType", 
    "currentNextLvlXP", 
    "currentXP", 
    "gainedXP", 
    "newLvl", 
    "oldGrade", 
    "oldGradeType", 
    "oldLvl", 
    "oldNextLvlXP", 
    "oldXP", 
    "vehCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrestigeProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrestigeProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGrade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGradeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentNextLvlXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 8

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.currentXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 7

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.gainedXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 11

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.newLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGrade

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGradeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldNextLvlXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 10

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.oldXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 9

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.PrestigeProgress.vehCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.progress_helpers.PrestigeProgress"
}

### gui.battle_results.progress.progress_helpers.componentConfigAdapter

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "_components", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_components_d", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_types_d", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_defaults", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_defaultAnimatedDogTag", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "_startingDogTag", 
      "type": "dog_tags_common.config.dog_tag_framework.StartingComponents"
    }, 
    {
      "name": "_defaults_d", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "dog_tags_common.components_config._ComponentConfigAdapter"
}

### gui.battle_results.progress.progress_helpers.createDogTagInfo

- Kind: function
- Signature: (componentId, dogTagType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.createPrestigeInfo

- Kind: function
- Signature: (vehCD, prestigeData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.getCurrentGrade

- Kind: function
- Signature: (currentLvl, vehCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.getCurrentProgress

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.getDogTagsProgress

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.getPrestigeProgress

- Kind: function
- Signature: (reusable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.getReceivedTokensInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.hasVehiclePrestige

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.isPMOperationAndMissionEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.isQuestCompleted

- Kind: function
- Signature: (_, pPrev, pCur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.mapGradeIDToUI

- Kind: function
- Signature: (gradeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.packQuestProgressData

- Kind: function
- Signature: (qID, allCommonQuests, qProgress, isCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.progress.progress_helpers.prestigePointsToXP

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.battle_results.progress.progress_helpers.DogTagProgress — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.DogTagProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.DogTagProgress — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.DogTagProgress._make (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.DogTagProgress — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.DogTagProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.DogTagProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.DogTagProgress.compGrade (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.DogTagProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.DogTagProgress.componentId (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.DogTagProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.DogTagProgress.dogTagType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.DogTagProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.DogTagProgress.unlockType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.DogTagProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.fini (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.init (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.postResult (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.init (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.start (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.IEventsCache.update (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.PrestigeProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.PrestigeProgress._make (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_METHOD → gui.battle_results.progress.progress_helpers.PrestigeProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGrade (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.currentGradeType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.currentNextLvlXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.currentXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.gainedXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.newLvl (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGrade (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.oldGradeType (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.oldLvl (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.oldNextLvlXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.oldXP (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — DECLARES_PROPERTY → gui.battle_results.progress.progress_helpers.PrestigeProgress.vehCD (Runtime property descriptor)
- gui.battle_results.progress.progress_helpers.PrestigeProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.progress_helpers — EXPOSES_RUNTIME_INSTANCE → dog_tags_common.components_config._ComponentConfigAdapter (Instance found in module global namespace)
- gui.battle_results.progress.progress_helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_results.progress.progress_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.progress.progress_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:14Z | runtime_introspection | Read-only REPL inventory: 156 symbols and 141 relationships.
