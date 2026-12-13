# gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover runtime API

- Module: gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:26Z
- Symbols: 222
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IEventsCache", 
    "MissionsTokenPopover", 
    "MissionsTokenPopoverMeta", 
    "QUESTS", 
    "RES_ICONS", 
    "TOKEN_SIZES", 
    "TOOLTIPS", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "makeTooltip", 
    "missionsSortFunc", 
    "ms", 
    "showMissionDetails", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache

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

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_populate", 
    "eventsCache", 
    "onBuyBtnClick", 
    "onQuestClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover.onBuyBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover.onQuestClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "as_setListDataProviderS", 
    "as_setStaticDataS", 
    "onBuyBtnClick", 
    "onQuestClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.as_setListDataProviderS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.as_setStaticDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.onBuyBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.onQuestClick

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPT

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getActionDescription

- Kind: method
- Signature: (cls, action)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getAddBottomVehType

- Kind: method
- Signature: (cls, alliance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getBonusName

- Kind: method
- Signature: (cls, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getDetailsDossier

- Kind: method
- Signature: (cls, battleTypeName, keyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getTokenTitle

- Kind: method
- Signature: (cls, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACH

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterQualitySourcePath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterTTBigIconPath

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.get128ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.get128DecorConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.get90ConditionIcon

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance17x19Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance32x32Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance32x32InactiveIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance54x54Icon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAllianceGoldIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAllianceIcon

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAwardBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAwardsCarouselIcon

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBadgeHighlightIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBadgeIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBadgeStripIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBlueprintFragment

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBlueprintTooltipLayout

- Kind: method
- Signature: (cls, totalParts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBonusHighlight

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBonusOverlay

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBusterSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getColorSettingsFilterImage

- Kind: method
- Signature: (cls, filterName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getContactStatusIcon

- Kind: method
- Signature: (cls, size, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getCrewBookIcon

- Kind: method
- Signature: (cls, size, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getCustomActionImage

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getCustomizationIcon

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getDefaultLeagueIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEpicAchievementIcon

- Kind: method
- Signature: (cls, size, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Kind: method
- Signature: (cls, tipNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardBadgesGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardBattleNum

- Kind: method
- Signature: (cls, cardinality)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardBg

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardGroup

- Kind: method
- Signature: (cls, groupNumber)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardIcon

- Kind: method
- Signature: (cls, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardNationFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardNationTankFlagIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardPlace

- Kind: method
- Signature: (cls, number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardRating

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardSignificative

- Kind: method
- Signature: (cls, param, method)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardTank

- Kind: method
- Signature: (cls, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardVehicleClass

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardVehicleLevel

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getExchangeRateBonusIcon

- Kind: method
- Signature: (cls, size, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFilterLevel

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFilterNation

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFilterVehicleType

- Kind: method
- Signature: (cls, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFreesSheetImg

- Kind: method
- Signature: (cls, branchID, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getItemBonus16x16

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getItemBonus42x42

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getLevelIcon

- Kind: method
- Signature: (cls, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getLootBoxBonusIcon

- Kind: method
- Signature: (cls, size, lootBoxType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getMapPath

- Kind: method
- Signature: (cls, geometryName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getMasteryLevel

- Kind: method
- Signature: (cls, masteryLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getNationEmblemIcon

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getParamsTooltipIcon

- Kind: method
- Signature: (cls, iconType, iconName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPawnedSheetImg

- Kind: method
- Signature: (cls, branchID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperation

- Kind: method
- Signature: (cls, id, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperationImage

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperationState

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperationTile

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehicleAwardImage

- Kind: method
- Signature: (cls, size, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehicleImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehiclePathsImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehicleSmallImg

- Kind: method
- Signature: (cls, id)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPrebattleConditionIcon

- Kind: method
- Signature: (cls, conditionName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPremiumBonusesSmallIcon

- Kind: method
- Signature: (cls, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getQuestDecoration

- Kind: method
- Signature: (cls, decorationId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getRentVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getResource

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSeasonBGImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSeasonImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSeasonShineImage

- Kind: method
- Signature: (cls, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSpecialIcon

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTokenImage

- Kind: method
- Signature: (cls, size, style)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTokenUndefinedImage

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTooltipFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTradeInNationFlag

- Kind: method
- Signature: (cls, nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getUniqueVehicleAwardIcon

- Kind: method
- Signature: (cls, size, vehName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getVehicleAwardIcon

- Kind: method
- Signature: (cls, size)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getVehicleTypeBigIcon

- Kind: method
- Signature: (cls, type, isElite)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getVehicleTypeVPanelIconPath

- Kind: method
- Signature: (cls, type)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.hasPremiumDaysAwardIcon

- Kind: method
- Signature: (cls, size, type, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_battleloading_tips

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_quests_tiles

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_vehicletypes_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_vehicletypes_gold

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.pingStatusIcon

- Kind: method
- Signature: (cls, status, color_blind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.questsStateIconOutline

- Kind: method
- Signature: (cls, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.vehicleTypeInactiveOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.vehicleTypeOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.vehicleTypeSilverOutline

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOKEN_SIZES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BIG", 
    "MEDIUM", 
    "SMALL"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.battleresults_efficiencyheader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.contact_status_inbattle

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.crewRole

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.customizationDisabledItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.customizationItemTab

- Kind: method
- Signature: (cls, typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_addparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_addparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_objparam_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_objparam_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_battles_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_param_all_all_body

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_param_all_all_header

- Kind: method
- Signature: (cls, key0, key1)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_rank

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_table_all_body

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_table_all_header

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_task_eventtype_full

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_task_eventtype_notfull

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_task_selection

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAdvancedDescription

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAdvancedHeaderShellType

- Kind: method
- Signature: (cls, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAvgParameterCommentKey

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAwardBody

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAwardHeader

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getHeaderBtnClickDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getHeaderBtnDesc

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getHeaderBtnTitle

- Kind: method
- Signature: (cls, btnType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getItemBoxTooltip

- Kind: method
- Signature: (cls, itemTypeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventName

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getRentLeftTypeLabel

- Kind: method
- Signature: (cls, rentType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Kind: method
- Signature: (cls, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.level

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.roleForSkill

- Kind: method
- Signature: (cls, role)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.tank_params_desc

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.template_all_short

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.vehicleparams_bonus_extra

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Kind: method
- Signature: (cls, key0)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.vehiclepreview_buybutton_all

- Kind: method
- Signature: (cls, key0, part)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.makeTooltip

- Kind: function
- Signature: (header=, body=, note=, attention=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.missionsSortFunc

- Kind: function
- Signature: (q)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.ms

- Kind: function
- Signature: (key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.showMissionDetails

- Kind: function
- Signature: (missionID, groupID)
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

- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — DECLARES_PROPERTY → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.as_setListDataProviderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.as_setStaticDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.onBuyBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta.onQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopoverMeta — INHERITS → gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover.onBuyBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover.onQuestClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.MissionsTokenPopover — INHERITS → gui.Scaleform.daapi.view.meta.MissionsTokenPopoverMeta.MissionsTokenPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.QUESTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.RES_ICONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOKEN_SIZES — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover.TOOLTIPS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.missions.regular.missions_token_popover — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:26Z | runtime_introspection | Read-only REPL inventory: 222 symbols and 221 relationships.
