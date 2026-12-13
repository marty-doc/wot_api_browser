# gui.impl.lobby.winback.winback_helpers runtime API

- Module: gui.impl.lobby.winback.winback_helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:13Z
- Symbols: 173
- Resources: 0

## Runtime symbols

### gui.impl.lobby.winback.winback_helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 43, 
  "attribute_names": [
    "BlueprintTypes", 
    "Enum", 
    "GOODIE_VARIETY", 
    "IEventsCache", 
    "IGoodiesCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "IWinbackController", 
    "OrderedDict", 
    "RESOURCES", 
    "RewardName", 
    "SELECTABLE_BONUS_NAME", 
    "SelectableTypes", 
    "TOKEN_TO_REWARD_MAPPING", 
    "WinbackQuestTypes", 
    "_logger", 
    "conditions", 
    "deepcopy", 
    "defaultdict", 
    "dependency", 
    "extendLastQuestBonuses", 
    "filterWinbackQuests", 
    "findFirst", 
    "first", 
    "getDiscountFromBlueprint", 
    "getDiscountFromGoody", 
    "getFragmentType", 
    "getLastWinbackQuestData", 
    "getLevelFromSelectableToken", 
    "getMergedBonusesFromDicts", 
    "getNonCompensationToken", 
    "getSortedWinbackQuests", 
    "getWinbackCompletedQuestsCount", 
    "getWinbackQuestsData", 
    "logging", 
    "mergeBonuses", 
    "typing"
  ]
}

### gui.impl.lobby.winback.winback_helpers.BlueprintTypes

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "blueprints.BlueprintTypes.BlueprintTypes"
}

### gui.impl.lobby.winback.winback_helpers.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.winback_helpers.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.Enum"
}

### gui.impl.lobby.winback.winback_helpers.GOODIE_VARIETY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "BOOSTER", 
    "BOOSTER_NAME", 
    "DEMOUNT_KIT", 
    "DEMOUNT_KIT_NAME", 
    "DISCOUNT", 
    "DISCOUNT_LIKE", 
    "DISCOUNT_NAME", 
    "MENTORING_LICENSE", 
    "MENTORING_LICENSE_NAME", 
    "NAME_TO_ID", 
    "RECERTIFICATION_FORM", 
    "RECERTIFICATION_FORM_NAME"
  ], 
  "bases": []
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache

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

### gui.impl.lobby.winback.winback_helpers.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IEventsCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKits

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscount

- Kind: method
- Signature: (self, discoutID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscounts

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodie

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodieByID

- Kind: method
- Signature: (self, goodieID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getItemByTargetValue

- Kind: method
- Signature: (self, targetValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicense

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicenses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForm

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForms

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IGoodiesCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IGoodiesCache"
}

### gui.impl.lobby.winback.winback_helpers.IItemsCache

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

### gui.impl.lobby.winback.winback_helpers.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

### gui.impl.lobby.winback.winback_helpers.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

### gui.impl.lobby.winback.winback_helpers.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

### gui.impl.lobby.winback.winback_helpers.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

### gui.impl.lobby.winback.winback_helpers.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

### gui.impl.lobby.winback.winback_helpers.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

### gui.impl.lobby.winback.winback_helpers.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IItemsCache"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext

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

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.ILobbyContext"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestIdx

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestType

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.getWinbackBattlesCountLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.hasWinbackOfferToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isModeAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isProgressionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isPromoEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackOfferToken

- Kind: method
- Signature: (self, offerToken)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackQuest

- Kind: method
- Signature: (self, quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.parseOfferToken

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackConfig

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackPromoURL

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.winback.winback_helpers.IWinbackController"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.fromkeys

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.iteritems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.iterkeys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.itervalues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.keys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.move_to_end

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.pop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.popitem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.setdefault

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.update

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.OrderedDict.values

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.winback.winback_helpers.OrderedDict"
}

### gui.impl.lobby.winback.winback_helpers.RewardName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "SELECTABLE_VEHICLE_DISCOUNT", 
    "SELECTABLE_VEHICLE_FOR_GIFT", 
    "VEHICLE_DISCOUNT", 
    "VEHICLE_FOR_GIFT", 
    "VEHICLE_FOR_RENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.winback.winback_helpers.SELECTABLE_BONUS_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.winback.winback_helpers.SelectableTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BLUEPRINTS", 
    "DISCOUNT", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.winback.winback_helpers.TOKEN_TO_REWARD_MAPPING

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPENSATION", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.winback.winback_helpers._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.winback.winback_helpers.deepcopy

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.winback.winback_helpers.extendLastQuestBonuses

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.filterWinbackQuests

- Kind: function
- Signature: (questsPairs, countCompletedQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getDiscountFromBlueprint

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getDiscountFromGoody

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getFragmentType

- Kind: function
- Signature: (ifragmentCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getLastWinbackQuestData

- Kind: function
- Signature: (sortedQuests, winBackData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getLevelFromSelectableToken

- Kind: function
- Signature: (tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getMergedBonusesFromDicts

- Kind: function
- Signature: (bonusesList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getNonCompensationToken

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getSortedWinbackQuests

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getWinbackCompletedQuestsCount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.getWinbackQuestsData

- Kind: function
- Signature: (sortedQuests, dailyQuestTokensCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.winback.winback_helpers.mergeBonuses

- Kind: function
- Signature: (bonuses)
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

- gui.impl.lobby.winback.winback_helpers.Enum — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IGoodiesCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IGoodiesCache — INHERITS → skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.getQuestType (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.isFinished (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — DECLARES_PROPERTY → gui.impl.lobby.winback.winback_helpers.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.impl.lobby.winback.winback_helpers.IWinbackController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — DECLARES_METHOD → gui.impl.lobby.winback.winback_helpers.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.OrderedDict — INHERITS → _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.RewardName — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.SelectableTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.WinbackQuestTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.winback.winback_helpers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_helpers — EXPOSES_RUNTIME_INSTANCE → blueprints.BlueprintTypes.BlueprintTypes (Instance found in module global namespace)
- gui.impl.lobby.winback.winback_helpers — IMPORTS → gui.server_events.conditions (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_helpers — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.winback.winback_helpers — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:13Z | runtime_introspection | Read-only REPL inventory: 173 symbols and 158 relationships.
