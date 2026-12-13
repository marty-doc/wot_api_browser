# gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:02Z
- Symbols: 206
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "BasicMissionsTab", 
    "BasicMissionsTabModel", 
    "CACHE_SYNC_REASON", 
    "DailyMissionsSectionPresenter", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "PM_BRANCH", 
    "PM_SWITCHES", 
    "PersonalMissionsWindgetPresenter", 
    "R", 
    "UpdateChildrenMixin", 
    "ViewComponent", 
    "WeeklyMissions", 
    "absolute_import", 
    "dependency", 
    "g_playerEvents", 
    "getSuitableVehicles", 
    "isWeeklyQuestsEnable", 
    "listvalues", 
    "typing", 
    "umgConfigSchema"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_BasicMissionsTab__isCampaignActive", 
    "_BasicMissionsTab__isCampaignCompleted", 
    "_BasicMissionsTab__isCampaignEnabled", 
    "_BasicMissionsTab__isCampaignStarted", 
    "_BasicMissionsTab__isPMOperationDisabled", 
    "_BasicMissionsTab__onCacheSyncCompleted", 
    "_BasicMissionsTab__onConfigModelUpdated", 
    "_BasicMissionsTab__onInventoryCacheSyncCompleted", 
    "_BasicMissionsTab__onServerSettingsChanged", 
    "_BasicMissionsTab__onVehiclesInventorySyncCompleted", 
    "_BasicMissionsTab__updatePersonalMissionSection", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getChildComponents", 
    "_getEvents", 
    "_onLoaded", 
    "_updateDailyBlockStatus", 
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

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignActive

- Kind: method
- Signature: (self, branchNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted

- Kind: method
- Signature: (self, reason, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._onLoaded

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._updateDailyBlockStatus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsDailySectionAvailable", 
    "getIsPMSectionAvailable", 
    "getIsWeeklySectionAvailable", 
    "setIsDailySectionAvailable", 
    "setIsPMSectionAvailable", 
    "setIsWeeklySectionAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsDailySectionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsPMSectionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsWeeklySectionAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsDailySectionAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsPMSectionAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsWeeklySectionAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.CACHE_SYNC_REASON

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter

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

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange

- Kind: method
- Signature: (self, ume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext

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

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_BRANCH

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_BRANCH"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_SWITCHES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "potapov_quests.PQ_SWITCHES"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PersonalMissionsWindgetPresenter__eventsCache", 
    "_PersonalMissionsWindgetPresenter__fillDetailProgress", 
    "_PersonalMissionsWindgetPresenter__fillModel", 
    "_PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation", 
    "_PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent", 
    "_PersonalMissionsWindgetPresenter__goToCampaigns", 
    "_PersonalMissionsWindgetPresenter__goToOperation", 
    "_PersonalMissionsWindgetPresenter__lobbyContext", 
    "_PersonalMissionsWindgetPresenter__onCacheSyncCompleted", 
    "_PersonalMissionsWindgetPresenter__onServerSettingsChanged", 
    "_PersonalMissionsWindgetPresenter__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress

- Kind: method
- Signature: (self, model, operation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation

- Kind: method
- Signature: (self, opsByID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent

- Kind: method
- Signature: (self, isWithoutAwardListBranchActivated, opsByID, unpackedOp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin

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

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_WeeklyMissions__createWeeklyMissionModel", 
    "_WeeklyMissions__fillWeeklyMissions", 
    "_WeeklyMissions__getCountdown", 
    "_WeeklyMissions__getCountdownF", 
    "_WeeklyMissions__getProgressFromQuest", 
    "_WeeklyMissions__getQuestData", 
    "_WeeklyMissions__getRerollCountdown", 
    "_WeeklyMissions__onReRoll", 
    "_WeeklyMissions__onSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_firstWeekDay", 
    "_getEvents", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLoading", 
    "_onRerollTimerEnd", 
    "_onServerSettingsChanged", 
    "_setRerollInProgress", 
    "_updateCountdownsUntilNextReroll", 
    "_updateModel", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "itemsCache", 
    "lobbyContext", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel

- Kind: method
- Signature: (self, weeklyQuest, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__fillWeeklyMissions

- Kind: method
- Signature: (self, viewModel, questData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdown

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdownF

- Kind: method
- Signature: (self, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getProgressFromQuest

- Kind: method
- Signature: (self, quest, conditionModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getQuestData

- Kind: method
- Signature: (self, weeklyQuests)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getRerollCountdown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onReRoll

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._firstWeekDay

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onLoading

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onRerollTimerEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onServerSettingsChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._setRerollInProgress

- Kind: method
- Signature: (self, model, questId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateCountdownsUntilNextReroll

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.getSuitableVehicles

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.isWeeklyQuestsEnable

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.listvalues

- Kind: function
- Signature: (d)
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

- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsDailySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsPMSectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.getIsWeeklySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsDailySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsPMSectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel.setIsWeeklySectionAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTabModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignActive (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isCampaignStarted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__isPMOperationDisabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onInventoryCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__onVehiclesInventorySyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._BasicMissionsTab__updatePersonalMissionSection (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab._updateDailyBlockStatus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.BasicMissionsTab — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__addRewardProgressChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._DailyMissionsSectionPresenter__updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.DailyMissionsSectionPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PM_SWITCHES — INHERITS → potapov_quests.PQ_SWITCHES (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillDetailProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__fillModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackFirstInProgressOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__findAndUnpackNextOpIfNoCurrent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToCampaigns (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__goToOperation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._PersonalMissionsWindgetPresenter__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.PersonalMissionsWindgetPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.UpdateChildrenMixin — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__createWeeklyMissionModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__fillWeeklyMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getCountdownF (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getProgressFromQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getQuestData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__getRerollCountdown (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onReRoll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._WeeklyMissions__onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onRerollTimerEnd (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._setRerollInProgress (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateCountdownsUntilNextReroll (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._updateModel (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions._firstWeekDay (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab.WeeklyMissions — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hub.tabs.basic.basic_missions_tab — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:02Z | runtime_introspection | Read-only REPL inventory: 206 symbols and 206 relationships.
