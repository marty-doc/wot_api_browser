# last_stand.gui.impl.lobby.tooltips.booster_tooltip runtime API

- Module: last_stand.gui.impl.lobby.tooltips.booster_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:17Z
- Symbols: 93
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.tooltips.booster_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BoosterTooltipModel", 
    "BoosterTooltipView", 
    "BoostersSettings", 
    "IEventsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getBoosterFactorsParam"
  ]
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getActivated", 
    "getBody", 
    "getBooster", 
    "setActivated", 
    "setBody", 
    "setBooster"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getActivated

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBody

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setActivated

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBody

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBooster

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "eventsCache", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoostersSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "BONUS_NAME", 
    "TOKEN_PREFIX", 
    "TOKEN_TTL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache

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

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings"
}

### last_stand.gui.impl.lobby.tooltips.booster_tooltip.getBoosterFactorsParam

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

- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel._initialize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getActivated (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.getBooster (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setActivated (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBody (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel.setBooster (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoosterTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.BoostersSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.fini (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActionEntities (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getActiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAffectedAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAllQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBattleQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getBoosterAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCompensation (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getCurrentEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getDailyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEconomicsAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getFutureEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getGroups (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getHiddenQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getItemAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getMotiveQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPersonalMissions (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getPremiumQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getProgressiveReward (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRankedQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getRentAction (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.init (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.start (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.stop (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.update (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.dailyQuests (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.isStarted (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.prefetcher (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.questsProgress (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings — DECLARES_METHOD → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.clear (Runtime class dictionary)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.flags (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.model (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.proxy (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings — DECLARES_PROPERTY → last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- last_stand.gui.impl.lobby.tooltips.booster_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:17Z | runtime_introspection | Read-only REPL inventory: 93 symbols and 95 relationships.
