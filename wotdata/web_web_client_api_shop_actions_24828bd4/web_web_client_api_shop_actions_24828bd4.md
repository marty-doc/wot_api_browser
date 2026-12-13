# web.web_client_api.shop.actions runtime API

- Module: web.web_client_api.shop.actions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:18Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### web.web_client_api.shop.actions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ActionsWebApiMixin", 
    "IEventsCache", 
    "W2CSchema", 
    "_filterActions", 
    "absolute_import", 
    "dependency", 
    "formatters", 
    "getAllActionsInfoIterator", 
    "w2c"
  ]
}

### web.web_client_api.shop.actions.ActionsWebApiMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "eventsCache", 
    "getActions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### web.web_client_api.shop.actions.ActionsWebApiMixin.getActions

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.ActionsWebApiMixin"
}

### web.web_client_api.shop.actions.IEventsCache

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

### web.web_client_api.shop.actions.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.shop.actions.IEventsCache"
}

### web.web_client_api.shop.actions.W2CSchema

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

### web.web_client_api.shop.actions._filterActions

- Kind: function
- Signature: (act)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.actions.getAllActionsInfoIterator

- Kind: function
- Signature: (actions, entities)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### web.web_client_api.shop.actions.w2c

- Kind: function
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

- web.web_client_api.shop.actions.ActionsWebApiMixin — DECLARES_METHOD → web.web_client_api.shop.actions.ActionsWebApiMixin.getActions (Runtime class dictionary)
- web.web_client_api.shop.actions.ActionsWebApiMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.clear (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.fini (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getActionEntities (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getActions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getActiveQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getAffectedAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getAllEvents (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getAllQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getBattleQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getBoosterAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getCompensation (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getCurrentEvents (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getDailyQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getEconomicsAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getEvents (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getFutureEvents (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getGroups (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getHiddenQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getItemAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getMotiveQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getPersonalMissions (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getPremiumQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getProgressiveReward (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getQuestByID (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getRankedQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getRentAction (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.init (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.start (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.stop (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_METHOD → web.web_client_api.shop.actions.IEventsCache.update (Runtime class dictionary)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_PROPERTY → web.web_client_api.shop.actions.IEventsCache.dailyQuests (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_PROPERTY → web.web_client_api.shop.actions.IEventsCache.isStarted (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_PROPERTY → web.web_client_api.shop.actions.IEventsCache.prefetcher (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_PROPERTY → web.web_client_api.shop.actions.IEventsCache.questsProgress (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache — DECLARES_PROPERTY → web.web_client_api.shop.actions.IEventsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.shop.actions.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- web.web_client_api.shop.actions.W2CSchema — INHERITS → web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.shop.actions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- web.web_client_api.shop.actions — IMPORTS → web.web_client_api.shop.formatters (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:18Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 62 relationships.
