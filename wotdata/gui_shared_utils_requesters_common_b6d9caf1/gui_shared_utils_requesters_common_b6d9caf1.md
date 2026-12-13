# gui.shared.utils.requesters.common runtime API

- Module: gui.shared.utils.requesters.common
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:44Z
- Symbols: 73
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.common

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseDelta", 
    "BigWorld", 
    "IEventsCache", 
    "RequestProcessor", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

### gui.shared.utils.requesters.common.BaseDelta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue", 
    "_hasEntryChanged", 
    "_initializePrevValues", 
    "_removeOutdatedValues", 
    "clear", 
    "eventsCache", 
    "getPrevValue", 
    "hasDiff", 
    "update", 
    "updatePrevValueToCurrentValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.common.BaseDelta._getDataIterator

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta._getDefaultValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta._hasEntryChanged

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta._initializePrevValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta._removeOutdatedValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta.getPrevValue

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta.hasDiff

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta.update

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.BaseDelta.updatePrevValueToCurrentValue

- Kind: method
- Signature: (self, entryId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.BaseDelta"
}

### gui.shared.utils.requesters.common.IEventsCache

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

### gui.shared.utils.requesters.common.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.IEventsCache"
}

### gui.shared.utils.requesters.common.RequestProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_RequestProcessor__cooldownCallback", 
    "cancel", 
    "isFired"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.utils.requesters.common.RequestProcessor._RequestProcessor__cooldownCallback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.RequestProcessor"
}

### gui.shared.utils.requesters.common.RequestProcessor.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.common.RequestProcessor"
}

### gui.shared.utils.requesters.common.RequestProcessor.isFired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.common.RequestProcessor"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta._hasEntryChanged (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta._initializePrevValues (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta._removeOutdatedValues (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta.clear (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta.getPrevValue (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta.hasDiff (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta.update (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — DECLARES_METHOD → gui.shared.utils.requesters.common.BaseDelta.updatePrevValueToCurrentValue (Runtime class dictionary)
- gui.shared.utils.requesters.common.BaseDelta — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.clear (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.fini (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getActions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getCompensation (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getGroups (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getItemAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getRentAction (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.init (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.start (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.stop (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_METHOD → gui.shared.utils.requesters.common.IEventsCache.update (Runtime class dictionary)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.common.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.common.IEventsCache.isStarted (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.common.IEventsCache.prefetcher (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.common.IEventsCache.questsProgress (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache — DECLARES_PROPERTY → gui.shared.utils.requesters.common.IEventsCache.waitForSync (Runtime property descriptor)
- gui.shared.utils.requesters.common.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.common.RequestProcessor — DECLARES_METHOD → gui.shared.utils.requesters.common.RequestProcessor._RequestProcessor__cooldownCallback (Runtime class dictionary)
- gui.shared.utils.requesters.common.RequestProcessor — DECLARES_METHOD → gui.shared.utils.requesters.common.RequestProcessor.cancel (Runtime class dictionary)
- gui.shared.utils.requesters.common.RequestProcessor — DECLARES_PROPERTY → gui.shared.utils.requesters.common.RequestProcessor.isFired (Runtime property descriptor)
- gui.shared.utils.requesters.common.RequestProcessor — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.common — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.common — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.common — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:44Z | runtime_introspection | Read-only REPL inventory: 73 symbols and 75 relationships.
