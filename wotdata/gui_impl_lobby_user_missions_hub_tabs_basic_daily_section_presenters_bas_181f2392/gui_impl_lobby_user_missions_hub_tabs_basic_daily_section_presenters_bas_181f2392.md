# gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter runtime API

- Module: gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:02Z
- Symbols: 139
- Resources: 0

## Runtime symbols

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "AdditionalRewardsTooltip", 
    "BackportTooltipWindow", 
    "BaseBlockPresenter", 
    "EVENT_BUS_SCOPE", 
    "ExtendedTextTooltip", 
    "IEventsCache", 
    "IGameSessionController", 
    "R", 
    "TViewModel", 
    "TabId", 
    "TooltipData", 
    "UpdateChildrenMixin", 
    "UserMissionsEvent", 
    "ViewComponent", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._fillBonusesArray

- Kind: method
- Signature: (bonusModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeader

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderWithCount

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._onLoading

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BackportTooltipWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_BaseBlockPresenter__onTabChange", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "_getListeners", 
    "_getTooltipData", 
    "_markQuestsAsVisited", 
    "_onLeaveTab", 
    "_onLoaded", 
    "_onSyncCompleted", 
    "createToolTip", 
    "createToolTipContent", 
    "eventsCache", 
    "gameSession", 
    "isInRequiredTab"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange

- Kind: method
- Signature: (self, ume)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._markQuestsAsVisited

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLeaveTab

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLoaded

- Kind: method
- Signature: (self, *_, **__)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.isInRequiredTab

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.EVENT_BUS_SCOPE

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ExtendedTextTooltip__stringifyKwargs", 
    "_ExtendedTextTooltip__text", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.battlesCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getCurfewBlockTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getDailyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getKickAtTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getParentControlNotificationMeta

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.incBattlesCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isAdult

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPlayTimeBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPrivateMessagesForbidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isSessionStartedThisDay

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.lastBanMsg

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.privateMessagesRestrictionReason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionStartedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UserMissionsEvent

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent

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

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

### gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.AdditionalRewardsTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BackportTooltipWindow — INHERITS → gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._BaseBlockPresenter__onTabChange (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._getTooltipData (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._markQuestsAsVisited (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLeaveTab (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onLoaded (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter._onSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter.isInRequiredTab (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — INHERITS → gui.impl.lobby.user_missions.hub.update_children_mixin.UpdateChildrenMixin (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.BaseBlockPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ExtendedTextTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isAdult (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.IGameSessionController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId._initialize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TabId — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin.update (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UpdateChildrenMixin — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.UserMissionsEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_METHOD → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.user_missions.hub.tabs.basic.daily_section.presenters.base_block_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:02Z | runtime_introspection | Read-only REPL inventory: 139 symbols and 140 relationships.
