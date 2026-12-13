# comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer runtime API

- Module: comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:16:33Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "CONDITION_GROUP_AND", 
    "IEventsCache", 
    "MISSIONS_STATES", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "findFirstConditionModel", 
    "getEventUIDataPacker", 
    "getFirstConditionModelFromQuestModel", 
    "packMissionItem"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.CONDITION_GROUP_AND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache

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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache"
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.MISSIONS_STATES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.findFirstConditionModel

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.getEventUIDataPacker

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.getFirstConditionModelFromQuestModel

- Kind: function
- Signature: (dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.packMissionItem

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

- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActionEntities (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getActiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAffectedAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAllQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBattleQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getBoosterAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCompensation (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getCurrentEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getDailyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEconomicsAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getFutureEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getGroups (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getHiddenQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getItemAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getMotiveQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPersonalMissions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getPremiumQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getProgressiveReward (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRankedQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getRentAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.start (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.stop (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_METHOD → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.update (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.dailyQuests (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.isStarted (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.prefetcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.questsProgress (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — DECLARES_PROPERTY → comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache.waitForSync (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer.MISSIONS_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_mission_packer — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:39:43Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 60 relationships.
