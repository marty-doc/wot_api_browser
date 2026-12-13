# gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view runtime API

- Module: gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:10Z
- Symbols: 95
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattlePassGoldMissionTooltipView", 
    "BattlePassGoldMissionTooltipViewModel", 
    "Currency", 
    "IEventsCache", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "first", 
    "viewitems"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BattlePassGoldMissionTooltipView__eventsCache", 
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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getDays", 
    "setCount", 
    "setDays"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.getCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.getDays

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.setCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.setDays

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings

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

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings"
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.viewitems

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

- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.getCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.getDays (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.setCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel.setDays (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.BattlePassGoldMissionTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.fini (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getActions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getCompensation (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getGroups (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getItemAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getRentAction (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.init (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.start (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.stop (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.isStarted (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.prefetcher (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.questsProgress (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings — DECLARES_METHOD → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.battle_pass.tooltips.battle_pass_gold_mission_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:54:02Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 95 relationships.
- 2026-12-13T12:23:10Z | runtime_introspection | Read-only REPL inventory: 95 symbols and 95 relationships.
