# battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view runtime API

- Module: battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:48Z
- Symbols: 64
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BRSections", 
    "CoinType", 
    "Currency", 
    "IBattleResultsService", 
    "R", 
    "RewardCurrencyTooltipView", 
    "RewardCurrencyTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "_DAILY_BONUS_CURRENCIES", 
    "_PREMIUM_BONUS_CURRENCIES", 
    "absolute_import", 
    "dependency", 
    "setEventInfo"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.BRSections

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "BATTLE_PASS", 
    "BONUSES", 
    "BR_AWARD_TOKENS", 
    "COMMON", 
    "FINANCE", 
    "FINANCE_PREM", 
    "FINISH_REASON", 
    "IN_BATTLE", 
    "LEADERBOARD", 
    "PERSONAL", 
    "PROGRESS", 
    "REWARDS", 
    "STATS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "BRCOIN", 
    "STPCOIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency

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

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.applyAdditionalBonus

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.areResultsPosted

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getAdditionalXPValue

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getResultsVO

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getStatsCtrl

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getVehicleForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusApplied

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusEnabled

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isCrewSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isXPToTManSameForArena

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.notifyBattleResultsPosted

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.postResult

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestEmblem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestResults

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.saveStatsSorting

- Kind: method
- Signature: (self, bonusType, iconType, sortDirection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.submitPlayerSatisfactionRating

- Kind: method
- Signature: (self, arenaUniqueID, rating)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_RewardCurrencyTooltipView__battleResults", 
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

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "dailyBonus", 
    "eventInfo", 
    "getCurrencyType", 
    "getDailyBonusType", 
    "getEventInfoType", 
    "getHasPremiumBonus", 
    "setCurrencyType", 
    "setHasPremiumBonus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.dailyBonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.eventInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getCurrencyType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getDailyBonusType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getEventInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getHasPremiumBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setCurrencyType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setHasPremiumBonus

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl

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

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings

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

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.setEventInfo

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

- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.BRSections — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.convertExternal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyExternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyInternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.postResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestResults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getCurrencyType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getDailyBonusType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getHasPremiumBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setCurrencyType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setHasPremiumBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.dailyBonus (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:05Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 65 relationships.
- 2026-12-13T12:14:48Z | runtime_introspection | Read-only REPL inventory: 64 symbols and 65 relationships.
