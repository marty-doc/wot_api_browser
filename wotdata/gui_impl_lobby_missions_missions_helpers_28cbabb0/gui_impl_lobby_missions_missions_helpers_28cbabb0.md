# gui.impl.lobby.missions.missions_helpers runtime API

- Module: gui.impl.lobby.missions.missions_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:00:17Z
- Symbols: 100
- Resources: 0

## Runtime symbols

### gui.impl.lobby.missions.missions_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "DefaultMissionsGuiHelper", 
    "IEventsCache", 
    "IItemsCache", 
    "IMissionsGuiHelper", 
    "MapboxMissionsGuiHelper", 
    "NUM_OF_COMMON_DAILY_QUESTS", 
    "PREMIUM_TYPE", 
    "RandomMissionsGuiHelper", 
    "RandomNP2MissionsGuiHelper", 
    "RewardProgressTypes", 
    "WinbackMissionsGuiHelper", 
    "areCommonQuestsCompleted", 
    "dependency", 
    "first", 
    "formatCompleteCount", 
    "getDailyEpicQuestToken", 
    "getQuestsToMarkAsViewed", 
    "getRewardProgressType", 
    "isEpicQuestEnabled", 
    "isPremiumPlusAccount", 
    "markQuestProgressAsViewed", 
    "needToUpdateQuestsInModel", 
    "needToUpdateQuestsInModelByIds", 
    "text_styles", 
    "typing"
  ]
}

### gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache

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

### gui.impl.lobby.missions.missions_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IEventsCache"
}

### gui.impl.lobby.missions.missions_helpers.IItemsCache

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

### gui.impl.lobby.missions.missions_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

### gui.impl.lobby.missions.missions_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

### gui.impl.lobby.missions.missions_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

### gui.impl.lobby.missions.missions_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

### gui.impl.lobby.missions.missions_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

### gui.impl.lobby.missions.missions_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

### gui.impl.lobby.missions.missions_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IItemsCache"
}

### gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.NUM_OF_COMMON_DAILY_QUESTS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE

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

### gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.activePremium

- Kind: method
- Signature: (cls, premMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE"
}

### gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.initialData

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE"
}

### gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.RewardProgressTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "DISABLED", 
    "EPICQUEST", 
    "WINBACK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

### gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isDailyMissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isPM3MissionsSupported

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper"
}

### gui.impl.lobby.missions.missions_helpers.areCommonQuestsCompleted

- Kind: function
- Signature: (quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.formatCompleteCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.getDailyEpicQuestToken

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.getQuestsToMarkAsViewed

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.getRewardProgressType

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.isEpicQuestEnabled

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.isPremiumPlusAccount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.markQuestProgressAsViewed

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.needToUpdateQuestsInModel

- Kind: function
- Signature: (quests, questsInModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.missions.missions_helpers.needToUpdateQuestsInModelByIds

- Kind: function
- Signature: (quests, questIdsInModel)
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

- gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.missions.missions_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.missions.missions_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.MapboxMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.activePremium (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.PREMIUM_TYPE.initialData (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.RandomNP2MissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.RewardProgressTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper — DECLARES_METHOD → gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- gui.impl.lobby.missions.missions_helpers.WinbackMissionsGuiHelper — INHERITS → gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- gui.impl.lobby.missions.missions_helpers — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.impl.lobby.missions.missions_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.missions.missions_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:00:17Z | runtime_introspection | Read-only REPL inventory: 100 symbols and 89 relationships.
