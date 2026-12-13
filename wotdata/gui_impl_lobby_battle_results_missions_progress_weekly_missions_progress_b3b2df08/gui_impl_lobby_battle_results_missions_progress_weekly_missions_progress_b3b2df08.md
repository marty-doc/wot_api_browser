# gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress runtime API

- Module: gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:16Z
- Symbols: 148
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IProgressionCategoryPresenter", 
    "R", 
    "TooltipData", 
    "ViewComponent", 
    "WeeklyMissionsProgressPresenter", 
    "WeeklyQuestProgressModel", 
    "WeeklyQuestsProgressModel", 
    "conditions", 
    "dependency", 
    "getBattleResults", 
    "getReceivedTokensInfo", 
    "getWeeklyMissionsBonusPacker", 
    "isWeeklyQuest", 
    "packBonusesWithTokensConvertionIfCompleted", 
    "showMissions"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache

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

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_WeeklyMissionsProgressPresenter__eventsCache", 
    "_WeeklyMissionsProgressPresenter__getTooltipData", 
    "_WeeklyMissionsProgressPresenter__onNavigate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getModel", 
    "_onLoading", 
    "_packBonuses", 
    "_updateModel", 
    "_updateProgress", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__onNavigate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getModel

- Kind: method
- Signature: (self, data, pCur, pPrev, reset, complete, questTokensConvertion, questTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._packBonuses

- Kind: method
- Signature: (self, pCur, model, data, questTokensConvertion, questTokensCount, complete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCurrentProgress", 
    "getEarned", 
    "getId", 
    "getIsCompleted", 
    "getNavigationEnabled", 
    "getTotalProgress", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCurrentProgress", 
    "setEarned", 
    "setId", 
    "setIsCompleted", 
    "setNavigationEnabled", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCommonConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getIsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getNavigationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCommonConditionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setIsCompleted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setNavigationEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getWeeklyQuests", 
    "getWeeklyQuestsType", 
    "onNavigate", 
    "setWeeklyQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.setWeeklyQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel"
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.getBattleResults

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.getReceivedTokensInfo

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.getWeeklyMissionsBonusPacker

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.isWeeklyQuest

- Kind: function
- Signature: (eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.packBonusesWithTokensConvertionIfCompleted

- Kind: function
- Signature: (pCur, model, event, questTokensConvertion, questTokensCount, tooltipData, bonusPacker, complete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.showMissions

- Kind: function
- Signature: (tab=, missionID=, groupID=, marathonPrefix=, anchor=, showDetails=True, subTab=, questId=, challengeID=)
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

- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._WeeklyMissionsProgressPresenter__onNavigate (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._getModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._packBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter._updateProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getPathToResource (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.getViewAlias (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyMissionsProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getEarned (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.getTotalProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setCurrentProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setEarned (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setId (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setIsCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setNavigationEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel.setTotalProgress (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.getWeeklyQuestsType (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel — DECLARES_METHOD → gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel.setWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress.WeeklyQuestsProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- gui.impl.lobby.battle_results.missions_progress.weekly_missions_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:20Z | runtime_introspection | Read-only REPL inventory: 148 symbols and 144 relationships.
