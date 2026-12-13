# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:02Z
- Symbols: 212
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "DAILY_QUESTS_CONFIG", 
    "DailyMissionsBlockPresenter", 
    "DailyMissionsSectionModel", 
    "DailyMissionsSectionPresenter", 
    "EVENT_BUS_SCOPE", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "PremiumConfigs", 
    "PremiumDailyMissionsBlockPresenter", 
    "R", 
    "RewardProgressBlockPresenter", 
    "RewardProgressTypes", 
    "TAB_ID", 
    "TabId", 
    "UpdateChildrenMixin", 
    "UserMissionsEvent", 
    "ViewComponent", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "isDailyQuestsEnable", 
    "isPremiumPlusAccount", 
    "isPremiumQuestsEnable"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DAILY_QUESTS_CONFIG

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_DailyMissionsBlockPresenter__fillDailyMissions", 
    "_DailyMissionsBlockPresenter__getCountdown", 
    "_DailyMissionsBlockPresenter__getCountdownF", 
    "_DailyMissionsBlockPresenter__onReRoll", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_arePremiumDailyMissionsCompleted", 
    "_cancelRerollTimer", 
    "_disableCompletedQuestAnimation", 
    "_finalize", 
    "_getEvents", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onPremiumTypeChanged", 
    "_onRerollTimerEnd", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_updateCountDowns", 
    "_updateCountdownUntilNextDay", 
    "_updateCountdownUntilNextReroll", 
    "_updateHasPremiumMissions", 
    "_updateModel", 
    "_updateRerollEnabled", 
    "createToolTipContent", 
    "eventsCache", 
    "lobbyContext", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__fillDailyMissions

- Kind: method
- Signature: (self, vm, quests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdownF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__onReRoll

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._arePremiumDailyMissionsCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._cancelRerollTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._disableCompletedQuestAnimation

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onPremiumTypeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onRerollTimerEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountDowns

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextDay

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextReroll

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateHasPremiumMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateRerollEnabled

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "dailyMissionsBlockStatus", 
    "getDailyMissionsBlockStatusType", 
    "getPremiumDailyMissionsBlockStatusType", 
    "getRewardProgressBlockStatusType", 
    "getTargetQuestId", 
    "premiumDailyMissionsBlockStatus", 
    "rewardProgressBlockStatus", 
    "setTargetQuestId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.dailyMissionsBlockStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getDailyMissionsBlockStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getPremiumDailyMissionsBlockStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getRewardProgressBlockStatusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getTargetQuestId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.premiumDailyMissionsBlockStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.rewardProgressBlockStatus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.setTargetQuestId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_DailyMissionsSectionPresenter__addRewardProgressChild", 
    "_DailyMissionsSectionPresenter__onServerSettingsChanged", 
    "_DailyMissionsSectionPresenter__onTabChange", 
    "_DailyMissionsSectionPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange

- Kind: method
- Signature: (self, ume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumConfigs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DAILY_BONUS", 
    "IS_PREFERRED_MAPS_ENABLED", 
    "PIGGY_BANK", 
    "PREFERRED_MAPS", 
    "PREM_QUESTS", 
    "PREM_SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onPremiumTypeChanged", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_updateModel", 
    "eventsCache", 
    "gameSession", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createWinbackQuestModel", 
    "_getEvents", 
    "_getWinbackOffersState", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_onSyncCompleted", 
    "_onTakeAllReward", 
    "_onTakeReward", 
    "_onUpdateBattlePassData", 
    "_onWinbackConfigUpdated", 
    "_updateBattlePassData", 
    "_updateCommonData", 
    "_updateEpicQuestProgress", 
    "_updateModel", 
    "_updateOffersData", 
    "_updateWinbackData", 
    "_updateWinbackQuestProgress", 
    "battlePassController", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "progressType", 
    "viewModel", 
    "winbackController"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._createWinbackQuestModel

- Kind: method
- Signature: (self, questNumber, questData, packer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getWinbackOffersState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeAllReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeReward

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateBattlePassData

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateCommonData

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateOffersData

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress

- Kind: method
- Signature: (self, vm)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.progressType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TAB_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BASIC", 
    "CHALLENGES", 
    "COMMON", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "update"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UserMissionsEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CHANGE_CONTENT_LAYOUT", 
    "CHANGE_TAB", 
    "TRANSITION_TO_MISSION"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.isDailyQuestsEnable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.isPremiumPlusAccount

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.isPremiumQuestsEnable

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

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__fillDailyMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__getCountdownF (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._DailyMissionsBlockPresenter__onReRoll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._arePremiumDailyMissionsCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._cancelRerollTimer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._disableCompletedQuestAnimation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onRerollTimerEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountDowns (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateCountdownUntilNextReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateHasPremiumMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter._updateRerollEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getDailyMissionsBlockStatusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getPremiumDailyMissionsBlockStatusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getRewardProgressBlockStatusType (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.getTargetQuestId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.setTargetQuestId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.dailyMissionsBlockStatus (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.premiumDailyMissionsBlockStatus (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel.rewardProgressBlockStatus (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.DailyMissionsSectionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumConfigs — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._PremiumDailyMissionsBlockPresenter__onBuyPremiumBtn (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onPremiumTypeChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.PremiumDailyMissionsBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_missions_block_presenter.BaseMissionsBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._createWinbackQuestModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._getWinbackOffersState (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeAllReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onTakeReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onUpdateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._onWinbackConfigUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateBattlePassData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateCommonData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateEpicQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateOffersData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter._updateWinbackQuestProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.progressType (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.RewardProgressTypes — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.TabId — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UpdateChildrenMixin — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.UserMissionsEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.daily_missions_section_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:02Z | runtime_introspection | Read-only REPL inventory: 212 symbols and 209 relationships.
