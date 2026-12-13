# gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap runtime API

- Module: gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:41Z
- Symbols: 173
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "IEventsCache", 
    "IItemsCache", 
    "IRankedBattlesController", 
    "IResetablePage", 
    "NOT_IN_LEAGUES_QUEST", 
    "PeriodicNotifier", 
    "RANKEDBATTLES_CONSTS", 
    "RankedBattlesSeasonGapView", 
    "RankedBattlesSeasonGapViewMeta", 
    "RankedDossierKeys", 
    "SeasonGapStates", 
    "SeasonResultTokenPatterns", 
    "UNDEFINED_LEAGUE_ID", 
    "ZERO_RANK_ID", 
    "_STATE_TO_BANNED_GAP_STATE", 
    "_STATE_TO_READY_GAP_STATE", 
    "_STATE_TO_ROLLED_GAP_STATE", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "season_gap_vos", 
    "time", 
    "time_utils"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.awardWindowShouldBeShown

- Kind: method
- Signature: (self, rankChangeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.clearRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.clearWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.doActionOnEntryPointClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getAlertBlock

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getAwardTypeByPoints

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getBonusBattlesMultiplier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientBonusBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientEfficiencyDiff

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientSeasonInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientShields

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCompensation

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCompletedYearQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCurrentDivision

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCurrentPointToCrystalRate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCurrentRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getDailyBattleQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getDivision

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getDivisions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getEntitlementEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getExpectedSeasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getLeagueRewards

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getMaxPossibleRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getMaxRank

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getQualificationQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getQuestsForRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRank

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRankChangeStatus

- Kind: method
- Signature: (self, changeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRankDisplayInfoForBattle

- Kind: method
- Signature: (self, rankID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRankedWelcomeCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksChain

- Kind: method
- Signature: (self, leftRequiredBorder, rightRequiredBorder)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksChainExt

- Kind: method
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksChanges

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksTops

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getSoundManager

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getStatsComposer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getSuitableVehicleLevels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getTotalQualificationBattles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getWebOpenPageCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getWebSeasonProvider

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearAwardsPointsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearLBSize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearLBState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearRewardPoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearRewards

- Kind: method
- Signature: (self, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasPrimeTimesTotalLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasSpecialSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasSuitableVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasVehicleRankedBonus

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isAccountMastered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isRankedPrbActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isRankedShopEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isSeasonRewarding

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isSuitableVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isUnset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isYearGap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isYearLBEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isYearRewardEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.runQuests

- Kind: method
- Signature: (self, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.setRankedWelcomeCallback

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.showRankedAwardWindow

- Kind: method
- Signature: (self, rankedInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.showRankedBattlePage

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.suitableVehicleIsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.updateClientValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.vehicleIsAvailableForBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.vehicleIsAvailableForRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IResetablePage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "reset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IResetablePage.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IResetablePage"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.NOT_IN_LEAGUES_QUEST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.PeriodicNotifier"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RANKEDBATTLES_CONSTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "INTRO_STATE_BEFORE_SEASON", 
    "INTRO_STATE_DISABLED", 
    "INTRO_STATE_NORMAL", 
    "RANKED_BATTLES_INFO_ID", 
    "RANKED_BATTLES_RANKS_ID", 
    "RANKED_BATTLES_RATING_ID", 
    "RANKED_BATTLES_REWARDS_ID", 
    "RANKED_BATTLES_REWARDS_LEAGUES_ID", 
    "RANKED_BATTLES_REWARDS_RANKEDS_ID", 
    "RANKED_BATTLES_REWARDS_YEAR_ID", 
    "RANKED_BATTLES_SHOP_ID", 
    "RANKED_BATTLES_YEAR_RATING_ID", 
    "RANKED_REWARDS_RANK_CURRENT", 
    "RANKED_REWARDS_RANK_LOCKED", 
    "RANKED_REWARDS_RANK_NEXT", 
    "RANKED_REWARDS_RANK_RECEIVED", 
    "RANKED_REWARDS_REWARDS_COUNT_4", 
    "RANKED_REWARDS_REWARDS_COUNT_5", 
    "RANKED_REWARDS_REWARDS_COUNT_7", 
    "RANKED_REWARDS_REWARD_SIZE_BIG", 
    "RANKED_REWARDS_REWARD_SIZE_SMALL", 
    "RANKED_REWARDS_YEAR_BIG", 
    "RANKED_REWARDS_YEAR_LARGE", 
    "RANKED_REWARDS_YEAR_MAIN_AVAILABLE_FOR", 
    "RANKED_REWARDS_YEAR_MEDIUM", 
    "RANKED_REWARDS_YEAR_SMALL", 
    "STATUS_ID_CURRENT", 
    "STATUS_ID_DONE", 
    "STATUS_ID_LOCK", 
    "WIDGET_MEDIUM_WIDTH", 
    "WIDGET_SMALL_WIDTH", 
    "YEAR_REWARD_SELECTED_STATUSES", 
    "YEAR_REWARD_STATUS_CURRENT", 
    "YEAR_REWARD_STATUS_CURRENT_CHOOSE", 
    "YEAR_REWARD_STATUS_CURRENT_FINAL", 
    "YEAR_REWARD_STATUS_LOCKED", 
    "YEAR_REWARD_STATUS_LOCKED_FINAL", 
    "YEAR_REWARD_STATUS_PASSED", 
    "YEAR_REWARD_STATUS_PASSED_FINAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_RankedBattlesSeasonGapView__TOKENS_ORDER", 
    "_RankedBattlesSeasonGapView__eventsCache", 
    "_RankedBattlesSeasonGapView__getNotLeagueQuest", 
    "_RankedBattlesSeasonGapView__getResultTokenPattern", 
    "_RankedBattlesSeasonGapView__getTillUpdateTime", 
    "_RankedBattlesSeasonGapView__hasSprinterToken", 
    "_RankedBattlesSeasonGapView__itemsCache", 
    "_RankedBattlesSeasonGapView__onTokensUpdate", 
    "_RankedBattlesSeasonGapView__rankedController", 
    "_RankedBattlesSeasonGapView__update", 
    "_RankedBattlesSeasonGapView__updateData", 
    "_RankedBattlesSeasonGapView__updateEfficiency", 
    "_RankedBattlesSeasonGapView__updateRating", 
    "_RankedBattlesSeasonGapView__updateStateByDossier", 
    "_RankedBattlesSeasonGapView__updateStateByTokens", 
    "_dispose", 
    "_populate", 
    "onBtnClick", 
    "reset"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RankedBattlesSeasonGapViewMeta.RankedBattlesSeasonGapViewMeta", 
    "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_page.IResetablePage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__getNotLeagueQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__getResultTokenPattern

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__getTillUpdateTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__hasSprinterToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__onTokensUpdate

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateStateByDossier

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateStateByTokens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView.onBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView.reset

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setDataS", 
    "as_setEfficiencyDataS", 
    "as_setRatingDataS", 
    "onBtnClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.as_setEfficiencyDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.as_setRatingDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.onBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedDossierKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ARCHIVE", 
    "SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.SeasonGapStates

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BANNED_IN_DIVISIONS", 
    "BANNED_IN_LEAGUES", 
    "BANNED_NOT_IN_DIVISIONS", 
    "BANNED_NOT_IN_SEASON", 
    "IN_DIVISIONS", 
    "IN_LEAGUES", 
    "NOT_IN_DIVISIONS", 
    "NOT_IN_SEASON", 
    "ROLLED_IN_DIVISIONS", 
    "ROLLED_IN_LEAGUES", 
    "ROLLED_NOT_IN_DIVISIONS", 
    "ROLLED_NOT_IN_SEASON", 
    "WAITING_IN_DIVISIONS", 
    "WAITING_IN_LEAGUES", 
    "WAITING_NOT_IN_DIVISIONS", 
    "WAITING_NOT_IN_SEASON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.SeasonResultTokenPatterns

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "RANKED_OFF_BANNED", 
    "RANKED_OFF_BRONZE_LEAGUE_TOKEN", 
    "RANKED_OFF_GOLD_LEAGUE_TOKEN", 
    "RANKED_OFF_ROLLED", 
    "RANKED_OFF_SILVER_LEAGUE_TOKEN", 
    "RANKED_OFF_SPRINTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.UNDEFINED_LEAGUE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.ZERO_RANK_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IRankedBattlesController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IResetablePage — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IResetablePage.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.IResetablePage — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.PeriodicNotifier — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RANKEDBATTLES_CONSTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.as_setEfficiencyDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.as_setRatingDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapViewMeta — INHERITS → gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__getNotLeagueQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__getResultTokenPattern (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__getTillUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__hasSprinterToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__onTokensUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateStateByDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._RankedBattlesSeasonGapView__updateStateByTokens (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView.onBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView.reset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — INHERITS → gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_page.IResetablePage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedBattlesSeasonGapView — INHERITS → gui.Scaleform.daapi.view.meta.RankedBattlesSeasonGapViewMeta.RankedBattlesSeasonGapViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.RankedDossierKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.SeasonGapStates — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap.SeasonResultTokenPatterns — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap — IMPORTS → gui.ranked_battles.ranked_builders.season_gap_vos (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rankedBattles.ranked_battles_season_gap — IMPORTS → time (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:41Z | runtime_introspection | Read-only REPL inventory: 173 symbols and 175 relationships.
