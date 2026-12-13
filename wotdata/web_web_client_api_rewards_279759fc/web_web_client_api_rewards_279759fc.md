# web.web_client_api.rewards runtime API

- Module: web.web_client_api.rewards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:17Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### web.web_client_api.rewards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ACCOUNT_DOSSIER_BLOCKS", 
    "DB_ID_TO_RECORD", 
    "Field", 
    "HIDDEN_BONUSES", 
    "IEventsCache", 
    "IItemsCache", 
    "RewardsWebApi", 
    "W2CSchema", 
    "WebCommandException", 
    "_RequestAchievementsSchema", 
    "_RequestMedalsSchema", 
    "_RequestQuestBonusSchema", 
    "_achievementBlockValidator", 
    "absolute_import", 
    "basestring", 
    "dependency", 
    "getAchievementFactory", 
    "itertools", 
    "viewitems", 
    "w2c", 
    "w2capi"
  ]
}

### web.web_client_api.rewards.Field

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "default", 
    "deprecated", 
    "hasType", 
    "hasValidator", 
    "required", 
    "type", 
    "validator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.rewards.Field.hasType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.Field"
}

### web.web_client_api.rewards.Field.hasValidator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.Field"
}

### web.web_client_api.rewards.IEventsCache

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

### web.web_client_api.rewards.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IEventsCache"
}

### web.web_client_api.rewards.IItemsCache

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

### web.web_client_api.rewards.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

### web.web_client_api.rewards.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

### web.web_client_api.rewards.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

### web.web_client_api.rewards.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

### web.web_client_api.rewards.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

### web.web_client_api.rewards.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

### web.web_client_api.rewards.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.rewards.IItemsCache"
}

### web.web_client_api.rewards.RewardsWebApi

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_RewardsWebApi__getBonusesInfoByQuestsBaseToken", 
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "eventsCache", 
    "getAchievements", 
    "getHandlers", 
    "itemsCache", 
    "requestQuestBonusesInfo", 
    "requestRewardInfo", 
    "w2c_name"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.rewards.RewardsWebApi._RewardsWebApi__getBonusesInfoByQuestsBaseToken

- Kind: method
- Signature: (self, questIdBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

### web.web_client_api.rewards.RewardsWebApi.getAchievements

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

### web.web_client_api.rewards.RewardsWebApi.getHandlers

- Kind: method
- Signature: (api)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

### web.web_client_api.rewards.RewardsWebApi.requestQuestBonusesInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

### web.web_client_api.rewards.RewardsWebApi.requestRewardInfo

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.rewards.RewardsWebApi"
}

### web.web_client_api.rewards.W2CSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema"
  ], 
  "bases": [
    "web.web_client_api.Schema"
  ]
}

### web.web_client_api.rewards.WebCommandException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### web.web_client_api.rewards._RequestAchievementsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "achievement_block", 
    "medal_ids"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.rewards._RequestMedalsSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "medal_ids"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.rewards._RequestQuestBonusSchema

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "quest_id_base"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

### web.web_client_api.rewards._achievementBlockValidator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.rewards.basestring

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Type basestring cannot be instantiated; it is the base for str and unicode.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.rewards.getAchievementFactory

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.rewards.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.rewards.w2c

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.rewards.w2capi

- Kind: function
- Signature: (name=, key=, finiHandlerName=)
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

- web.web_client_api.rewards.Field — DECLARES_METHOD → web.web_client_api.rewards.Field.hasType (Runtime class dictionary)
- web.web_client_api.rewards.Field — DECLARES_METHOD → web.web_client_api.rewards.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.rewards.Field — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getFutureEvents (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_METHOD → web.web_client_api.rewards.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.rewards.IEventsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.rewards.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.rewards.IItemsCache — DECLARES_METHOD → web.web_client_api.rewards.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache — DECLARES_METHOD → web.web_client_api.rewards.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache — DECLARES_METHOD → web.web_client_api.rewards.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache — DECLARES_METHOD → web.web_client_api.rewards.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.rewards.IItemsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.rewards.IItemsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.rewards.IItemsCache — DECLARES_PROPERTY → web.web_client_api.rewards.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.rewards.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.rewards.RewardsWebApi — DECLARES_METHOD → web.web_client_api.rewards.RewardsWebApi._RewardsWebApi__getBonusesInfoByQuestsBaseToken (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi — DECLARES_METHOD → web.web_client_api.rewards.RewardsWebApi.getAchievements (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi — DECLARES_METHOD → web.web_client_api.rewards.RewardsWebApi.getHandlers (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi — DECLARES_METHOD → web.web_client_api.rewards.RewardsWebApi.requestQuestBonusesInfo (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi — DECLARES_METHOD → web.web_client_api.rewards.RewardsWebApi.requestRewardInfo (Runtime class dictionary)
- web.web_client_api.rewards.RewardsWebApi — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.rewards.WebCommandException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.rewards._RequestAchievementsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards._RequestMedalsSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards._RequestQuestBonusSchema — INHERITS → web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.rewards.basestring — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.rewards — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.rewards — IMPORTS → itertools (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:17Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 82 relationships.
