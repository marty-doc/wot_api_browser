# gui.server_events runtime API

- Module: gui.server_events
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:46Z
- Symbols: 194
- Resources: 0

## Runtime symbols

### gui.server_events

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "EventsCache", 
    "IBattleMattersController", 
    "IEventsCache", 
    "_EventsCache", 
    "anniversary_helper", 
    "awards", 
    "awards_formatters", 
    "battle_royale_formatters", 
    "bonuses", 
    "bonuses_wot_plus", 
    "caches", 
    "cond_formatters", 
    "conditions", 
    "daily_quests", 
    "event_items", 
    "events_constants", 
    "events_dispatcher", 
    "events_helpers", 
    "finders", 
    "formatters", 
    "getBattleMattersController", 
    "getServerEventsConfig", 
    "modifiers", 
    "parsers", 
    "personal_missions_cache", 
    "personal_missions_navigation", 
    "personal_progress", 
    "pm_constants", 
    "prefetcher", 
    "recruit_helper", 
    "settings", 
    "weekly_quests"
  ]
}

### gui.server_events.IBattleMattersController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "fini", 
    "getBattleMattersQuests", 
    "getCompensationBattleMattersQuests", 
    "getCompletedBattleMattersQuests", 
    "getCompletedBattleMattersQuestsCount", 
    "getCountBattleMattersQuests", 
    "getCurrentQuest", 
    "getDelayedRewardCurrencyToken", 
    "getDelayedRewardToken", 
    "getFinalQuest", 
    "getIntermediateQuests", 
    "getNotCompletedBattleMattersQuests", 
    "getQuestByIdx", 
    "getQuestProgress", 
    "getQuestsWithDelayedReward", 
    "getRegularBattleMattersQuests", 
    "getSelectedVehicle", 
    "hasAccessToken", 
    "hasDelayedRewards", 
    "hasDelayedRewardsInQuest", 
    "hasLinkedIntermediateQuest", 
    "init", 
    "isActive", 
    "isBattleMattersQuest", 
    "isBattleMattersQuestID", 
    "isCompensationBattleMattersQuest", 
    "isCompensationBattleMattersQuestID", 
    "isEnabled", 
    "isFinalQuest", 
    "isFinished", 
    "isIntermediateBattleMattersQuest", 
    "isIntermediateBattleMattersQuestID", 
    "isPaused", 
    "isRegularBattleMattersQuest", 
    "isRegularBattleMattersQuestID", 
    "onFinish", 
    "onStateChanged", 
    "progressWatcher", 
    "showAwardView"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.IBattleMattersController.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getCompensationBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getCompletedBattleMattersQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getCountBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getCurrentQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getDelayedRewardCurrencyToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getDelayedRewardToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getFinalQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getIntermediateQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getNotCompletedBattleMattersQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getQuestByIdx

- Kind: method
- Signature: (self, questIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getQuestsWithDelayedReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getRegularBattleMattersQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.getSelectedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.hasAccessToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.hasDelayedRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.hasDelayedRewardsInQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.hasLinkedIntermediateQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isCompensationBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isCompensationBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isFinalQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isRegularBattleMattersQuest

- Kind: method
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.isRegularBattleMattersQuestID

- Kind: method
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.progressWatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IBattleMattersController.showAwardView

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IBattleMattersController"
}

### gui.server_events.IEventsCache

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

### gui.server_events.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events.IEventsCache"
}

### gui.server_events._EventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 105, 
  "attribute_names": [
    "USER_QUESTS", 
    "_EventsCache__battleRoyaleController", 
    "_EventsCache__clearCache", 
    "_EventsCache__clearInvalidateCallback", 
    "_EventsCache__clearQuestsItemsCache", 
    "_EventsCache__convertQuests2actions", 
    "_EventsCache__epicController", 
    "_EventsCache__getActionsData", 
    "_EventsCache__getActionsEntitiesData", 
    "_EventsCache__getAnnouncedActions", 
    "_EventsCache__getCommonQuestsIterator", 
    "_EventsCache__getDailyQuestsData", 
    "_EventsCache__getDailyQuestsIterator", 
    "_EventsCache__getEventsData", 
    "_EventsCache__getPersonalMissionsHiddenQuests", 
    "_EventsCache__getPersonalQuestsData", 
    "_EventsCache__getQuestsData", 
    "_EventsCache__getUnitData", 
    "_EventsCache__getUnitRestrictions", 
    "_EventsCache__getUnitXpFactors", 
    "_EventsCache__getWeeklyQuestsData", 
    "_EventsCache__getWeeklyQuestsIterator", 
    "_EventsCache__invalidateCompensations", 
    "_EventsCache__invalidateData", 
    "_EventsCache__loadInvalidateCallback", 
    "_EventsCache__onDailyQuestsInfoChange", 
    "_EventsCache__onInvalidateNearestQuests", 
    "_EventsCache__onLockedQuestsChanged", 
    "_EventsCache__onServerSettingsChange", 
    "_EventsCache__onWeeklyQuestsInfoChange", 
    "_EventsCache__syncActionsWithQuests", 
    "_getActions", 
    "_getActionsGroups", 
    "_getCachedQuest", 
    "_getDailyQuests", 
    "_getQuests", 
    "_getQuestsGroups", 
    "_makeAction", 
    "_makeQuest", 
    "_makeQuestsRelations", 
    "battle_matters", 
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
    "lobbyContext", 
    "prefetcher", 
    "questsProgress", 
    "rankedController", 
    "rareAchievesCache", 
    "requestQuestProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync", 
    "weeklyQuests"
  ], 
  "bases": [
    "skeletons.gui.server_events.IEventsCache"
  ]
}

### gui.server_events._EventsCache._EventsCache__clearCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__clearInvalidateCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__clearQuestsItemsCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__convertQuests2actions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getActionsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getActionsEntitiesData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getCommonQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getDailyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getDailyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getEventsData

- Kind: method
- Signature: (cls, eventsTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getPersonalMissionsHiddenQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getPersonalQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getUnitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getUnitRestrictions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getUnitXpFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getWeeklyQuestsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__getWeeklyQuestsIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__invalidateCompensations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__invalidateData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__loadInvalidateCallback

- Kind: method
- Signature: (self, duration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__onDailyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__onInvalidateNearestQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__onLockedQuestsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__onServerSettingsChange

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__onWeeklyQuestsInfoChange

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._EventsCache__syncActionsWithQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._getActionsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._getCachedQuest

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._getQuestsGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._makeAction

- Kind: method
- Signature: (self, aID, aData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._makeQuest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache._makeQuestsRelations

- Kind: method
- Signature: (cls, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.requestQuestProgress

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.update

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events._EventsCache.weeklyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.server_events._EventsCache"
}

### gui.server_events.getBattleMattersController

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.server_events.getServerEventsConfig

- Kind: function
- Signature: (manager)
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

- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.fini (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCompensationBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCompletedBattleMattersQuestsCount (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCountBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getCurrentQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getDelayedRewardCurrencyToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getDelayedRewardToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getFinalQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getIntermediateQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getNotCompletedBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getQuestByIdx (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getQuestProgress (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getQuestsWithDelayedReward (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getRegularBattleMattersQuests (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.getSelectedVehicle (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasAccessToken (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasDelayedRewards (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasDelayedRewardsInQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.hasLinkedIntermediateQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.init (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isActive (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isCompensationBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isCompensationBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isEnabled (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isFinalQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isFinished (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isIntermediateBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isPaused (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isRegularBattleMattersQuest (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.isRegularBattleMattersQuestID (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_METHOD → gui.server_events.IBattleMattersController.showAwardView (Runtime class dictionary)
- gui.server_events.IBattleMattersController — DECLARES_PROPERTY → gui.server_events.IBattleMattersController.progressWatcher (Runtime property descriptor)
- gui.server_events.IBattleMattersController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.clear (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.fini (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getActions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getCompensation (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getGroups (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getItemAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getRentAction (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.init (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.start (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.stop (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_METHOD → gui.server_events.IEventsCache.update (Runtime class dictionary)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.isStarted (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.prefetcher (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.questsProgress (Runtime property descriptor)
- gui.server_events.IEventsCache — DECLARES_PROPERTY → gui.server_events.IEventsCache.waitForSync (Runtime property descriptor)
- gui.server_events.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__clearCache (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__clearInvalidateCallback (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__clearQuestsItemsCache (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__convertQuests2actions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getActionsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getActionsEntitiesData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getAnnouncedActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getCommonQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getDailyQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getDailyQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getEventsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getPersonalMissionsHiddenQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getPersonalQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getUnitData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getUnitRestrictions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getUnitXpFactors (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getWeeklyQuestsData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__getWeeklyQuestsIterator (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__invalidateCompensations (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__invalidateData (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__loadInvalidateCallback (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onDailyQuestsInfoChange (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onInvalidateNearestQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onLockedQuestsChanged (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onServerSettingsChange (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__onWeeklyQuestsInfoChange (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._EventsCache__syncActionsWithQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getActionsGroups (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getCachedQuest (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getDailyQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._getQuestsGroups (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._makeAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._makeQuest (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache._makeQuestsRelations (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.clear (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.fini (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getActionEntities (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getActiveQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAffectedAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAllEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAllQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getBattleQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getBoosterAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getCompensation (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getCurrentEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getDailyQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getEconomicsAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getFutureEvents (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getGroups (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getHiddenQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getItemAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getMotiveQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getPersonalMissions (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getPremiumQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getProgressiveReward (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestByID (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getRankedQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getRentAction (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.init (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.requestQuestProgress (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.start (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.stop (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_METHOD → gui.server_events._EventsCache.update (Runtime class dictionary)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.dailyQuests (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.isStarted (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.prefetcher (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.questsProgress (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.waitForSync (Runtime property descriptor)
- gui.server_events._EventsCache — DECLARES_PROPERTY → gui.server_events._EventsCache.weeklyQuests (Runtime property descriptor)
- gui.server_events._EventsCache — INHERITS → skeletons.gui.server_events.IEventsCache (Runtime class __bases__)
- gui.server_events — IMPORTS → gui.server_events.EventsCache (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.anniversary_helper (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.awards (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.awards_formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.battle_royale_formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.bonuses (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.bonuses_wot_plus (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.caches (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.cond_formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.daily_quests (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.event_items (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.events_constants (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.events_dispatcher (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.events_helpers (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.finders (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.formatters (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.modifiers (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.parsers (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.personal_missions_cache (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.personal_missions_navigation (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.personal_progress (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.pm_constants (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.prefetcher (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.recruit_helper (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.settings (Runtime module namespace reference)
- gui.server_events — IMPORTS → gui.server_events.weekly_quests (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:46Z | runtime_introspection | Read-only REPL inventory: 194 symbols and 218 relationships.
