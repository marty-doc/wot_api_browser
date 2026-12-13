# gui.impl.lobby.account_dashboard.features.premium_quests_feature runtime API

- Module: gui.impl.lobby.account_dashboard.features.premium_quests_feature
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:53:18Z
- Symbols: 157
- Resources: 0

## Runtime symbols

### gui.impl.lobby.account_dashboard.features.premium_quests_feature

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "DailyTabs", 
    "Event", 
    "FeatureItem", 
    "IEventsCache", 
    "IGameSessionController", 
    "IItemsCache", 
    "ILobbyContext", 
    "PREMIUM_TYPE", 
    "PremQuestsController", 
    "PremiumConfigs", 
    "PremiumQuestsFeature", 
    "PremiumQuestsModel", 
    "dependency", 
    "isPremiumQuestsEnable", 
    "premMissionsSortFunc", 
    "replaceNoneKwargsModel", 
    "showDailyQuests"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.DailyTabs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "PREMIUM_MISSIONS", 
    "QUESTS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_fillModel", 
    "createPopOverContent", 
    "createToolTipContent", 
    "fill", 
    "finalize", 
    "getViewModel", 
    "initialize"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.fill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.getViewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache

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

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache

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

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext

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

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "AFFECTING_TYPES", 
    "AFFECTING_TYPES_SET", 
    "ANY", 
    "BASIC", 
    "NONE", 
    "PLUS", 
    "TYPES_SORTED", 
    "VIP", 
    "activePremium", 
    "initialData"
  ], 
  "bases": []
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "eventsCache", 
    "finalize", 
    "gameSession", 
    "getCompletedQuestsCount", 
    "initialise", 
    "update"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.getCompletedQuestsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.initialise

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.update

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_PREMIUM", 
    "_PremiumQuestsFeature__onPremiumChange", 
    "_PremiumQuestsFeature__onServerSettingsChange", 
    "_PremiumQuestsFeature__updateModel", 
    "_fillModel", 
    "_gameSession", 
    "_itemsCache", 
    "_lobbyContext", 
    "finalize", 
    "initialize", 
    "onClick"
  ], 
  "bases": [
    "gui.impl.lobby.account_dashboard.features.base.FeatureItem"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__updateModel

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.onClick

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getCompletedMissionsCount", 
    "getIsEnabled", 
    "onClick", 
    "setCompletedMissionsCount", 
    "setIsEnabled"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getCompletedMissionsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getIsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setCompletedMissionsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setIsEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel"
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.isPremiumQuestsEnable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.premMissionsSortFunc

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.account_dashboard.features.premium_quests_feature.showDailyQuests

- Kind: function
- Signature: (subTab=, questId=)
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

- gui.impl.lobby.account_dashboard.features.premium_quests_feature.DailyTabs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.fill (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.getViewModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.FeatureItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.getCompletedQuestsCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.initialise (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController.update (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremQuestsController — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onPremiumChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._PremiumQuestsFeature__updateModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature._fillModel (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.finalize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature.onClick (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsFeature — INHERITS → gui.impl.lobby.account_dashboard.features.base.FeatureItem (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getCompletedMissionsCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setCompletedMissionsCount (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel — DECLARES_METHOD → gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature.PremiumQuestsModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.account_dashboard.features.premium_quests_feature — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:18Z | runtime_introspection | Read-only REPL inventory: 157 symbols and 152 relationships.
