# holiday_ops.helpers.ho_piggy_bank_helper runtime API

- Module: holiday_ops.helpers.ho_piggy_bank_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:20Z
- Symbols: 137
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_piggy_bank_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "GuestsQuestsConsts", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "List", 
    "PiggyBankConfigHelper", 
    "Set", 
    "_COLLECTION_TOKEN", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getPiggyBankStatus", 
    "listvalues", 
    "typing", 
    "viewkeys"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.GuestsQuestsConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CONFIG_NAME", 
    "GUESTS", 
    "QUEST", 
    "QUEST_BONUS", 
    "QUEST_DEPENDENCIES", 
    "QUEST_ID", 
    "QUEST_PRICE", 
    "QUEST_REWARDS", 
    "TOKEN", 
    "TOKENS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache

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

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache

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

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache"
}

### holiday_ops.helpers.ho_piggy_bank_helper.List

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.list", 
    "typing.MutableSequence"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "getHOGuestsQuestsConfig", 
    "getMaxCollectingResources", 
    "getTokensRewardsIDs", 
    "questsFilter"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getHOGuestsQuestsConfig

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getMaxCollectingResources

- Kind: method
- Signature: (cls, questsTokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getTokensRewardsIDs

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

### holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.questsFilter

- Kind: method
- Signature: (cls, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper"
}

### holiday_ops.helpers.ho_piggy_bank_helper.Set

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

### holiday_ops.helpers.ho_piggy_bank_helper._COLLECTION_TOKEN

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.ho_piggy_bank_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_piggy_bank_helper.getPiggyBankStatus

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_piggy_bank_helper.listvalues

- Kind: function
- Signature: (d)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_piggy_bank_helper.viewkeys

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

- holiday_ops.helpers.ho_piggy_bank_helper.GuestsQuestsConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.items (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_piggy_bank_helper.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.List — INHERITS → __builtin__.list (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.List — INHERITS → typing.MutableSequence (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getMaxCollectingResources (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.getTokensRewardsIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper — DECLARES_METHOD → holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper.questsFilter (Runtime class dictionary)
- holiday_ops.helpers.ho_piggy_bank_helper.PiggyBankConfigHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.Set — INHERITS → __builtin__.set (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper.Set — INHERITS → typing.MutableSet (Runtime class __bases__)
- holiday_ops.helpers.ho_piggy_bank_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_piggy_bank_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:20Z | runtime_introspection | Read-only REPL inventory: 137 symbols and 135 relationships.
