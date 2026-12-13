# gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:22Z
- Symbols: 81
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AwardSheetPresenter", 
    "FreeSheetPopover", 
    "FreeSheetPopoverMeta", 
    "IEventsCache", 
    "PERSONAL_MISSIONS", 
    "PM_BRANCH", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "events_dispatcher", 
    "operator", 
    "text_styles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "Size", 
    "_AwardSheetPresenter__navigation", 
    "getIcon", 
    "getPawnedIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter.getIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter.getPawnedIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_FreeSheetPopover__ANIMATION_DELAY", 
    "_FreeSheetPopover__eventsCache", 
    "_FreeSheetPopover__update", 
    "_dispose", 
    "_populate", 
    "onTaskClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover._FreeSheetPopover__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover.onTaskClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setDataS", 
    "as_setListDataProviderS", 
    "onTaskClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta.as_setDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta.as_setListDataProviderS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta.onTaskClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 264, 
  "attribute_names": [
    "ALLIANCE_0_DETAILS", 
    "ALLIANCE_0_NAME", 
    "ALLIANCE_1_DETAILS", 
    "ALLIANCE_1_NAME", 
    "ALLIANCE_2_DETAILS", 
    "ALLIANCE_2_NAME", 
    "ALLIANCE_3_DETAILS", 
    "ALLIANCE_3_NAME", 
    "ALLIANCE_ALL_DETAILS_ENUM", 
    "ALLIANCE_ALL_NAME_ENUM", 
    "AWARDSSCREEN_ACCEPTBTN_LABEL", 
    "AWARDSSCREEN_CLOSEBTN_LABEL", 
    "AWARDSSCREEN_DESCRIPTION_EMAILCONFIRMATION", 
    "AWARDSSCREEN_HEADER", 
    "AWARDSSCREEN_HEADEREXTRA", 
    "AWARDSSCREEN_HEADER_FULLYCOMPLETED", 
    "AWARDSVIEW_CLOSEBTN_LABEL", 
    "AWARDSVIEW_DESCRIPTION", 
    "AWARDSVIEW_MAINAWARDS_TITLE", 
    "AWARDSVIEW_VEHICLEAWARD_MAINAWARD", 
    "BONUS_DESCR_ALL_ENUM", 
    "BONUS_DESCR_ATTEMPTS_CARD", 
    "BONUS_DESCR_ATTEMPTS_POSTBATTLE", 
    "BONUS_DESCR_PROGRESS_CARD", 
    "BONUS_DESCR_PROGRESS_POSTBATTLE", 
    "BONUS_MULTIPLIER_ATTEMPTS", 
    "BONUS_MULTIPLIER_PROGRESS", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE0", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE1", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE2", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE3", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TEXT_ALLIANCE_ENUM", 
    "CHAINTOOLTIPDATA_DESCRIPTION_TITLE", 
    "CONDITIONS_BATTLESLEFT_BOTTOMLABEL", 
    "CONDITIONS_BIATHLON_LABEL_ADD", 
    "CONDITIONS_BIATHLON_LABEL_MAIN", 
    "CONDITIONS_COMPLETED_BOTTOMLABEL", 
    "CONDITIONS_COUNTER_LABEL_ADD", 
    "CONDITIONS_COUNTER_LABEL_MAIN", 
    "CONDITIONS_CURRENTPROGRESS_BOTTOMLABEL", 
    "CONDITIONS_FAILED_BOTTOMLABEL", 
    "CONDITIONS_LIMITED_LABEL_ADD", 
    "CONDITIONS_LIMITED_LABEL_MAIN", 
    "CONDITIONS_LIMITER_LABEL", 
    "CONDITIONS_LIMITER_NEW_LABEL", 
    "CONDITIONS_ORGROUP", 
    "CONDITIONS_SERIES_LABEL_ADD", 
    "CONDITIONS_SERIES_LABEL_MAIN", 
    "CONDITIONS_UNLIMITED_LABEL_ADD", 
    "CONDITIONS_UNLIMITED_LABEL_MAIN", 
    "DETAILEDVIEW_COMPLETEBTNLABEL", 
    "DETAILEDVIEW_CONDITIONLABEL", 
    "DETAILEDVIEW_CONDITIONSFULLYLABEL", 
    "DETAILEDVIEW_CONDITIONSLABEL", 
    "DETAILEDVIEW_DISCARDBTNLABEL", 
    "DETAILEDVIEW_INFOPANEL_HEADER", 
    "DETAILEDVIEW_ORCONDITION", 
    "DETAILEDVIEW_RECRUITBTNLABEL", 
    "DETAILEDVIEW_RETRYBTNLABEL", 
    "DETAILEDVIEW_STARTBTNLABEL", 
    "DETAILEDVIEW_STATUS_COMPLETED", 
    "DETAILEDVIEW_STATUS_FULLYCOMPLETED", 
    "DETAILEDVIEW_STATUS_INPROGRESS", 
    "DETAILEDVIEW_STATUS_NA", 
    "DETAILEDVIEW_STATUS_RETURNSHEET", 
    "DETAILEDVIEW_STATUS_SHEETUSED", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_ADDITIONALCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_BODY", 
    "DETAILEDVIEW_TOOLTIPS_COMMONCONDITIONS_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_DISCARDBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_BODY", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_DISABLED_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_HOLDAWARDSHEETBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_LOCKED", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RECRUITBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETRYBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_RETURNAWARDLISTBTN_HEADER", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_BODY", 
    "DETAILEDVIEW_TOOLTIPS_STARTBTN_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_BUTTON", 
    "FOURFREESHEETSOBTAINEDPOPUP_HEADER", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_PM2_PAWNEDDESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_DESCR", 
    "FOURFREESHEETSOBTAINEDPOPUP_REGULAR_PAWNEDDESCR", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLE", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_PM2_TITLERIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRLEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_DESCRRIGHT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLE", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLELEFT", 
    "FREESHEETOBTAINEDPOPUP_REGULAR_TITLERIGHT", 
    "FREESHEETPOPOVER_FREESHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_FREESHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_DESCR_NOONE", 
    "FREESHEETPOPOVER_PAWNEDSHEETSINFO_TITLE", 
    "FREESHEETPOPOVER_TITLE", 
    "HEADER_BACKBTN_DESCRLABEL_CAMPAIGN", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_OPERATION", 
    "HEADER_BACKBTN_LABEL", 
    "NAVIGATION_BACKBUTTON_ASSEMBLING", 
    "NAVIGATION_BACKBUTTON_CAMPAIGNSELECTOR", 
    "NAVIGATION_BACKBUTTON_DASHBOARD", 
    "NAVIGATION_BACKBUTTON_MISSIONS", 
    "NAVIGATION_BACKBUTTON_REWARDS", 
    "OPERATIONINFO_AWARDSBUTTON_LABEL", 
    "OPERATIONINFO_CHAINVEHREQ", 
    "OPERATIONINFO_LABEL", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_DAYS", 
    "OPERATIONINFO_OPERATIONBTN_POSTPONED_LESSTHANDAY", 
    "OPERATIONINFO_TITLE", 
    "OPERATIONS_COMPLETED_DESC", 
    "OPERATIONS_CURRENT_DESC", 
    "OPERATIONS_FULLYCOMPLETED_DESC", 
    "OPERATIONS_LOCKED_DESC", 
    "OPERATIONS_TITLE1", 
    "OPERATIONS_TITLE10", 
    "OPERATIONS_TITLE11", 
    "OPERATIONS_TITLE2", 
    "OPERATIONS_TITLE3", 
    "OPERATIONS_TITLE4", 
    "OPERATIONS_TITLE5", 
    "OPERATIONS_TITLE6", 
    "OPERATIONS_TITLE7", 
    "OPERATIONS_TITLE8", 
    "OPERATIONS_TITLE9", 
    "OPERATIONS_UNLOCKED_DESC", 
    "OPERATIONTITLE_LABEL_DONE", 
    "OPERATIONTITLE_LABEL_EXCELLENTDONE", 
    "OPERATIONTITLE_LABEL_INPROGRESS_PM2", 
    "OPERATIONTITLE_LABEL_INPROGRESS_REGULAR", 
    "OPERATIONTITLE_LABEL_LOCKED", 
    "OPERATIONTITLE_LABEL_NOTSTARTED", 
    "OPERATIONTITLE_LABEL_NOTSTARTEDNOVEHICLE", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_PM2", 
    "OPERATIONTITLE_LABEL_NOVEHICLE_REGULAR", 
    "OPERATIONTITLE_LABEL_TOMASTER", 
    "OPERATIONTITLE_LABEL_UNLOCKED_PM2", 
    "OPERATIONTITLE_LABEL_UNLOCKED_REGULAR", 
    "OPERATIONTITLE_TITLE", 
    "OPERATIONUNLOCKEDWINDOW_AWARDTEXT", 
    "OPERATIONUNLOCKEDWINDOW_DESCR", 
    "OPERATIONUNLOCKEDWINDOW_HEADER", 
    "OPERATIONUNLOCKEDWINDOW_NEXTBUTTON", 
    "OPERATIONUNLOCKEDWINDOW_TITLE", 
    "PAGES_BUTTON_INFOPAGE_DESCRIPTION", 
    "PAGES_BUTTON_VIDEO_DESCRIPTION", 
    "PERSONALMISSIONAWARDVIEW_AWARD_FREESHEET", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_ADDITIONALAWARDS", 
    "PERSONALMISSIONAWARDVIEW_BOTTOMTABS_AWARDS_MAINAWARDS", 
    "PERSONALMISSIONAWARDVIEW_SUBTITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_ONE", 
    "PERSONALMISSIONAWARDVIEW_TITLE_PERFECT", 
    "PERSONALMISSIONFIRSTENTRYVIEW_ACKNOWLEDGEBTN", 
    "PERSONALMISSIONFIRSTENTRYVIEW_DETAILEDDESCRIPTION_BTNBACK", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTCHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTGUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_BLUEPRINTHULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_CHASSIS", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_ENGINE", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_GUN", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULL", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_HULLANDTURRET", 
    "PERSONALMISSIONSPLANREGION_MAINAWARD_RADIO", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_RECRUITBTN", 
    "PERSONALMISSIONS_TANKGIRLSPOPOVER_TITLE", 
    "PERSONALMISSIONS_VIDEO_TITLE",

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.chainNameByVehicleType

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getAllianceChainTooltipDescr

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getAllianceDetails

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getAllianceName

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getMultiplierDescr

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.sheetNoVehicleWarning

- Kind: method
- Signature: (cls, mpType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS"
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PM_BRANCH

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

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover._ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.viewitems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.viewvalues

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

- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter.getIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter.getPawnedIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.AwardSheetPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta.as_setListDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta.onTaskClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover._FreeSheetPopover__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover.onTaskClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.FreeSheetPopover — INHERITS → gui.Scaleform.daapi.view.meta.FreeSheetPopoverMeta.FreeSheetPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.chainNameByVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getAllianceChainTooltipDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getAllianceDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getAllianceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.getMultiplierDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS.sheetNoVehicleWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PERSONAL_MISSIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover.PM_BRANCH — INHERITS → potapov_quests.PQ_BRANCH (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover — IMPORTS → gui.server_events.events_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.personal.free_sheet_popover — IMPORTS → operator (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:22Z | runtime_introspection | Read-only REPL inventory: 81 symbols and 81 relationships.
