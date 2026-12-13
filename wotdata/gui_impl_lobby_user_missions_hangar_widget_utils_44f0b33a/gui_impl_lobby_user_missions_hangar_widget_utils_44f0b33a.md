# gui.impl.lobby.user_missions.hangar_widget.utils runtime API

- Module: gui.impl.lobby.user_missions.hangar_widget.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:01Z
- Symbols: 101
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hangar_widget.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "CONDITION_GROUP_AND", 
    "DailyMissionItemPacker", 
    "DailyMissionModel", 
    "EventInfoModel", 
    "IEventsCache", 
    "MISSIONS_STATES", 
    "MissionItemPacker", 
    "R", 
    "WeeklyMissionItemPacker", 
    "WidgetQuestModel", 
    "absolute_import", 
    "addSpecialConditions", 
    "backport", 
    "dependency", 
    "findFirstConditionModel", 
    "getCountdown", 
    "getEventUIDataPacker", 
    "typing"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.utils.CONDITION_GROUP_AND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker._getFirstConditionModelFromQuestModel

- Kind: method
- Signature: (self, dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker.packSpecificMissionItem

- Kind: method
- Signature: (self, model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIsRerollEnabled", 
    "setIsRerollEnabled"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.getIsRerollEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.setIsRerollEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getActiveDateTimeString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDailyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDateTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getStatus

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getTillTimeString

- Kind: method
- Signature: (cls, timeValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getWeeklyProgressResetTimeUTC

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getDailyProgressResetTimeDelta

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getTimerMsg

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache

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

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.MISSIONS_STATES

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

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packMissionItem", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker._getFirstConditionModelFromQuestModel

- Kind: method
- Signature: (self, dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packMissionItem

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packSpecificMissionItem

- Kind: method
- Signature: (self, model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getFirstConditionModelFromQuestModel", 
    "packSpecificMissionItem"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel

- Kind: method
- Signature: (self, dailyQuestModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker.packSpecificMissionItem

- Kind: method
- Signature: (self, model, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getCommonConditionId", 
    "getCountdown", 
    "getMissionType", 
    "getSpecialConditionIds", 
    "getSpecialConditionIdsType", 
    "setBonuses", 
    "setCommonConditionId", 
    "setCountdown", 
    "setMissionType", 
    "setSpecialConditionIds"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel"
  ]
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCommonConditionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getMissionType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIdsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCommonConditionId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCountdown

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setMissionType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setSpecialConditionIds

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel"
}

### gui.impl.lobby.user_missions.hangar_widget.utils.addSpecialConditions

- Kind: function
- Signature: (model, commonCondition, specialConditionIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hangar_widget.utils.findFirstConditionModel

- Kind: function
- Signature: (root)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hangar_widget.utils.getCountdown

- Kind: function
- Signature: (missionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hangar_widget.utils.getEventUIDataPacker

- Kind: function
- Signature: (event)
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

- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionItemPacker — INHERITS → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.getIsRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel.setIsRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.DailyMissionModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.hub.tabs.basic_missions.common.mission_base_model.MissionBaseModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.EventInfoModel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hangar_widget.utils.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.MISSIONS_STATES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker._getFirstConditionModelFromQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker.packSpecificMissionItem (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WeeklyMissionItemPacker — INHERITS → gui.impl.lobby.user_missions.hangar_widget.utils.MissionItemPacker (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.getSpecialConditionIdsType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCommonConditionId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setMissionType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel.setSpecialConditionIds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.utils.WidgetQuestModel — INHERITS → gui.impl.gen.view_models.views.lobby.user_missions.common.base_quest_model.BaseQuestModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget.utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:01Z | runtime_introspection | Read-only REPL inventory: 101 symbols and 98 relationships.
