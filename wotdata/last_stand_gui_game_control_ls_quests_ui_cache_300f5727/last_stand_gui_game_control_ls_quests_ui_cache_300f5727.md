# last_stand.gui.game_control.ls_quests_ui_cache runtime API

- Module: last_stand.gui.game_control.ls_quests_ui_cache
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:01Z
- Symbols: 74
- Resources: 0

## Runtime symbols

### last_stand.gui.game_control.ls_quests_ui_cache

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "EVENT_CLIENT_DATA", 
    "Event", 
    "IEventsCache", 
    "ILSQuestsUICache", 
    "LSQuestsUICache", 
    "LS_QUESTS_PREFIX", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "typing", 
    "viewitems"
  ]
}

### last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "ACTION_ENTITIES", 
    "ACTION_ENTITIES_REV", 
    "ACTION_REV", 
    "ANNOUNCED_ACTION_DATA", 
    "ANNOUNCED_ACTION_DATA_REV", 
    "DAILY_QUESTS", 
    "DAILY_QUESTS_REV", 
    "FALLOUT", 
    "FALLOUT_REV", 
    "FEATURES_SWITCH", 
    "FEATURES_SWITCH_REV", 
    "INGAME_EVENTS", 
    "INGAME_EVENTS_REV", 
    "NOTIFICATIONS", 
    "NOTIFICATIONS_REV", 
    "NUMBER_OF_ANNOUNCED_ACTIONS_STEPS", 
    "OFFER", 
    "OFFER_REV", 
    "PERSONAL_QUEST", 
    "PERSONAL_QUEST_REV", 
    "QUEST", 
    "QUEST_REV", 
    "REVISION", 
    "SQUAD_BONUSES", 
    "SQUAD_BONUSES_REV", 
    "WEEKLY_QUESTS", 
    "WEEKLY_QUESTS_REV"
  ], 
  "bases": []
}

### last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA.REVISION

- Kind: method
- Signature: (id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA"
}

### last_stand.gui.game_control.ls_quests_ui_cache.Event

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

### last_stand.gui.game_control.ls_quests_ui_cache.Event.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.Event"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache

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

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getQuests", 
    "onCacheUpdated", 
    "onSyncCompleted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_eventsCache", 
    "_onQuestsUpdated", 
    "_onSyncCompleted", 
    "_updateCache", 
    "fini", 
    "getQuests", 
    "onLobbyStarted"
  ], 
  "bases": [
    "last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache"
  ]
}

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onQuestsUpdated

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._updateCache

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.onLobbyStarted

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache"
}

### last_stand.gui.game_control.ls_quests_ui_cache.LS_QUESTS_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### last_stand.gui.game_control.ls_quests_ui_cache.g_clientUpdateManager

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

### last_stand.gui.game_control.ls_quests_ui_cache.viewitems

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

- last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.EVENT_CLIENT_DATA.REVISION (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.Event — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.Event.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.Event — INHERITS → __builtin__.list (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — DECLARES_PROPERTY → last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.game_control.ls_quests_ui_cache.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.ILSQuestsUICache — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onQuestsUpdated (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._onSyncCompleted (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache._updateCache (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.fini (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.getQuests (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache — DECLARES_METHOD → last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache.onLobbyStarted (Runtime class dictionary)
- last_stand.gui.game_control.ls_quests_ui_cache.LSQuestsUICache — INHERITS → last_stand.skeletons.ls_quests_ui_cache.ILSQuestsUICache (Runtime class __bases__)
- last_stand.gui.game_control.ls_quests_ui_cache — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- last_stand.gui.game_control.ls_quests_ui_cache — IMPORTS → helpers.dependency (Runtime module namespace reference)
- last_stand.gui.game_control.ls_quests_ui_cache — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:01Z | runtime_introspection | Read-only REPL inventory: 74 symbols and 72 relationships.
