# holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter runtime API

- Module: holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:14Z
- Symbols: 220
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "DAILY_QUESTS_CONFIG", 
    "HO_RANDOM_RESOURCE", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "ILobbyContext", 
    "PluginPath", 
    "ViewComponent", 
    "ViewModel", 
    "WinbackIntroPresenter", 
    "absolute_import", 
    "dailyQuestsSortFunc", 
    "dependency"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.DAILY_QUESTS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.HO_RANDOM_RESOURCE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext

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

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "BACKGROUND", 
    "DAILYQUESTS", 
    "INFOPAGE", 
    "LOOTBOXSYSTEM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addArrayProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addBoolProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addCommand

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addMapProperty

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addNumberProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addProperty

- Kind: method
- Signature: (self, name, propertyType, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addPropertyAsPyObjectEntity

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addRealProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addResourceProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addStringProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewModelProperty

- Kind: method
- Signature: (self, name, defaultValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewProperty

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getArray

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getBool

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getMap

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getNumber

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getReal

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getResource

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getString

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getValue

- Kind: method
- Signature: (self, index, propertyType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getView

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getViewModel

- Kind: method
- Signature: (self, index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setArray

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setBool

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setMap

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setNumber

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setReal

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setResource

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setString

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setValue

- Kind: method
- Signature: (self, index, propertyType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setView

- Kind: method
- Signature: (self, index, pyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setViewModel

- Kind: method
- Signature: (self, index, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.commit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.hold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.rollback

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.transaction

- Kind: method
- Signature: (*args, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_WinbackIntroPresenter__eventsCache", 
    "_WinbackIntroPresenter__hoController", 
    "_WinbackIntroPresenter__lobbyContext", 
    "_WinbackIntroPresenter__onDailyQuestsChanged", 
    "_WinbackIntroPresenter__onServerSettingsChanged", 
    "_WinbackIntroPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onDailyQuestsChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.dailyQuestsSortFunc

- Kind: function
- Signature: (q)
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

- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.start (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.PluginPath — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.ViewModel — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onDailyQuestsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._WinbackIntroPresenter__update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter.WinbackIntroPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.winback_intro_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:14Z | runtime_introspection | Read-only REPL inventory: 220 symbols and 217 relationships.
