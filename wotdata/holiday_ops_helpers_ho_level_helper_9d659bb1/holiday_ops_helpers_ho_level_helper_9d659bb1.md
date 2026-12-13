# holiday_ops.helpers.ho_level_helper runtime API

- Module: holiday_ops.helpers.ho_level_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:19Z
- Symbols: 151
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_level_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "HolidayOpsAtmospherePresenter", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "LevelInfo", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getHOGeneralConfig", 
    "getHORecruitInfo", 
    "getLevelIndexes", 
    "ho_constants", 
    "holiday_ops", 
    "logging", 
    "range", 
    "typing"
  ]
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_HolidayOpsAtmospherePresenter__hoController", 
    "getAtmosphereLevelLimits", 
    "getAtmosphereMaxLevelLimit", 
    "getLevel", 
    "getLevelProgress", 
    "getMaxLevel", 
    "getNextLevel", 
    "getPointsLimitByLevel", 
    "getReachedLevel", 
    "getTotalAtmospherePoints", 
    "isMaxLevel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevelProgress

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getNextLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getPointsLimitByLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getReachedLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.isMaxLevel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache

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

### holiday_ops.helpers.ho_level_helper.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IEventsCache"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController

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

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_LevelInfo__bonusProcessing", 
    "_LevelInfo__bonuses", 
    "_LevelInfo__eventsCache", 
    "_LevelInfo__hoController", 
    "_LevelInfo__level", 
    "_LevelInfo__questID", 
    "_LevelInfo__tankmanInfo", 
    "_LevelInfo__tankmanToken", 
    "getBonuses", 
    "getTankmanInfo", 
    "hasTankSlot", 
    "hasTankman", 
    "isAchieved", 
    "isCurrent", 
    "isLastLevel", 
    "isQuestCompleted", 
    "level", 
    "updateBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_level_helper.LevelInfo._LevelInfo__bonusProcessing

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.getTankmanInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankSlot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.isAchieved

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.isCurrent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.isLastLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.isQuestCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.level

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper.LevelInfo.updateBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.LevelInfo"
}

### holiday_ops.helpers.ho_level_helper._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### holiday_ops.helpers.ho_level_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_level_helper.getHOGeneralConfig

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_level_helper.getHORecruitInfo

- Kind: function
- Signature: (recruitID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_level_helper.getLevelIndexes

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.helpers.ho_level_helper.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### holiday_ops.helpers.ho_level_helper.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

### holiday_ops.helpers.ho_level_helper.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_level_helper.range"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereLevelLimits (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getAtmosphereMaxLevelLimit (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getLevelProgress (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getMaxLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getNextLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getPointsLimitByLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getReachedLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.getTotalAtmospherePoints (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter.isMaxLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.HolidayOpsAtmospherePresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo._LevelInfo__bonusProcessing (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.getBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.getTankmanInfo (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.hasTankman (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.isAchieved (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.isCurrent (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.isLastLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.isQuestCompleted (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.level (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.LevelInfo.updateBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.LevelInfo — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper.range — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.range._newrange__getitem_slice (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.range — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.range.count (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.range — DECLARES_METHOD → holiday_ops.helpers.ho_level_helper.range.index (Runtime class dictionary)
- holiday_ops.helpers.ho_level_helper.range — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.range.start (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.range — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.range.step (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.range — DECLARES_PROPERTY → holiday_ops.helpers.ho_level_helper.range.stop (Runtime property descriptor)
- holiday_ops.helpers.ho_level_helper.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- holiday_ops.helpers.ho_level_helper — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.ho_level_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper — IMPORTS → holiday_ops_common.ho_constants (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper — IMPORTS → holiday_ops_common.items.holiday_ops (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.helpers.ho_level_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:19Z | runtime_introspection | Read-only REPL inventory: 151 symbols and 151 relationships.
