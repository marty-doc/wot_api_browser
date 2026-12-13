# holiday_ops.helpers.ho_surprise_banner_helper runtime API

- Module: holiday_ops.helpers.ho_surprise_banner_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:32:20Z
- Symbols: 178
- Resources: 0

## Runtime symbols

### holiday_ops.helpers.ho_surprise_banner_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "CONFIG_NAME", 
    "Event", 
    "EventBannerState", 
    "GeneralConsts", 
    "HOSurpriseBannerHelper", 
    "IEventsCache", 
    "IHolidayOpsController", 
    "ILobbyContext", 
    "Notifiable", 
    "PeriodicNotifier", 
    "absolute_import", 
    "dependency", 
    "g_clientUpdateManager", 
    "getHOGeneralConfig", 
    "time_utils"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.CONFIG_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState"
}

### holiday_ops.helpers.ho_surprise_banner_helper.GeneralConsts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ATMOSPHERE_LEVEL_LIMITS", 
    "CONFIG_NAME", 
    "EVENT_END_TIME", 
    "EVENT_START_TIME", 
    "FRIEND_SERVICE_ENABLED", 
    "FRIEND_SERVICE_REQUEST_DELAY", 
    "HANGAR_NAME_REROLL_TOKEN", 
    "HANGAR_NAME_SET_TOKEN", 
    "MAX_NAME_DESCRIPTION_ID", 
    "MAX_NAME_TITLE_ID", 
    "RESOURCE_CONVERTER_COEFFICIENTS", 
    "SURPRISE_TOKEN", 
    "TOKEN_EXPIRY_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_HOSurpriseBannerHelper__addEventHandlers", 
    "_HOSurpriseBannerHelper__eventsCache", 
    "_HOSurpriseBannerHelper__getSurpriseTokenQuest", 
    "_HOSurpriseBannerHelper__getTimer", 
    "_HOSurpriseBannerHelper__hoController", 
    "_HOSurpriseBannerHelper__lobbyContext", 
    "_HOSurpriseBannerHelper__onServerSettingsChanged", 
    "_HOSurpriseBannerHelper__onTokensChanged", 
    "_HOSurpriseBannerHelper__removeEventHandlers", 
    "_HOSurpriseBannerHelper__timerUpdate", 
    "_HOSurpriseBannerHelper__update", 
    "clear", 
    "getBannerState", 
    "isEntryPointAvailable", 
    "onLobbyInited", 
    "surpriseToken"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications.Notifiable"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__addEventHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getSurpriseTokenQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onTokensChanged

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__removeEventHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__timerUpdate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.getBannerState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.isEntryPointAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.onLobbyInited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.surpriseToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache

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

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController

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

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToys

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysByType

- Kind: method
- Signature: (self, objectType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysInSlot

- Kind: method
- Signature: (self, slot)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.chooseXPBonus

- Kind: method
- Signature: (self, choiceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.convertResources

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.customizationObjects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getAllCollectedToysId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getEnvironmentState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangToyEffectEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarEdgeColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarNameMask

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getInstalledToyInSlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLastViewedTab

- Kind: method
- Signature: (self, menuName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getNumberOfSlotsByType

- Kind: method
- Signature: (self, slotType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getPiggyTokensCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getSlotDescrs

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getTokenCount

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToyDescr

- Kind: method
- Signature: (toyID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToysBySlot

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.hangToy

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isDogObtainTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isRestoringSlots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSacksMarkerShown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSuspended

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isTokenReceived

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.prepareNotifications

- Kind: method
- Signature: (self, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.requester

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.resourceCollecting

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sacksHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sendSeenToys

- Kind: method
- Signature: (self, slotID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Kind: method
- Signature: (self, spaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setHangToyEffectEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Kind: method
- Signature: (self, isTriggered)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Kind: method
- Signature: (self, isVisited)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsSacksMarker

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setLastViewedTab

- Kind: method
- Signature: (self, menuName, tabName, isReset)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setPiggyTokensCount

- Kind: method
- Signature: (self, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeFrom

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeTo

- Kind: method
- Signature: (self, resource)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setSomethingVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.showStateMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.surpriseBannerHelper

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext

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

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext"
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "addNotificator", 
    "addNotificators", 
    "clearNotification", 
    "startNotification", 
    "stopNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificator

- Kind: method
- Signature: (self, notificator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificators

- Kind: method
- Signature: (self, *notificators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.clearNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.startNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

### holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.stopNotification

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.Notifiable"
}

### holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getNextNotificationDelta"
  ], 
  "bases": [
    "gui.shared.utils.scheduled_notifications._Notifier"
  ]
}

### holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier._getNextNotificationDelta

- Kind: method
- Signature: (self, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier"
}

### holiday_ops.helpers.ho_surprise_banner_helper.g_clientUpdateManager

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

### holiday_ops.helpers.ho_surprise_banner_helper.getHOGeneralConfig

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

- holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState._initialize (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.EventBannerState — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.GeneralConsts — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__addEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getSurpriseTokenQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__getTimer (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__onTokensChanged (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__removeEventHandlers (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__timerUpdate (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper._HOSurpriseBannerHelper__update (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.getBannerState (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.isEntryPointAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper.surpriseToken (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.HOSurpriseBannerHelper — INHERITS → gui.shared.utils.scheduled_notifications.Notifiable (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.init (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.start (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.update (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.IHolidayOpsController — INHERITS → skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — DECLARES_PROPERTY → holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.helpers.ho_surprise_banner_helper.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificator (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.addNotificators (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.clearNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.startNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.Notifiable.stopNotification (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.Notifiable — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier — DECLARES_METHOD → holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier._getNextNotificationDelta (Runtime class dictionary)
- holiday_ops.helpers.ho_surprise_banner_helper.PeriodicNotifier — INHERITS → gui.shared.utils.scheduled_notifications._Notifier (Runtime class __bases__)
- holiday_ops.helpers.ho_surprise_banner_helper — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.helpers.ho_surprise_banner_helper — IMPORTS → Event (Runtime module namespace reference)
- holiday_ops.helpers.ho_surprise_banner_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.helpers.ho_surprise_banner_helper — IMPORTS → helpers.time_utils (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:32:20Z | runtime_introspection | Read-only REPL inventory: 178 symbols and 178 relationships.
