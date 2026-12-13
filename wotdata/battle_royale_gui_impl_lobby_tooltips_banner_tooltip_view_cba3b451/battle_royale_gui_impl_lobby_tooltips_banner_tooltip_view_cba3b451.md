# battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view runtime API

- Module: battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:38:04Z
- Symbols: 79
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BannerTooltipView", 
    "BannerTooltipViewModel", 
    "BattleRoyaleModeState", 
    "BattleRoyalePerfProblems", 
    "IBattleRoyaleController", 
    "PERFORMANCE_RISK_MAPPING", 
    "PerformanceRisk", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "setEventInfo"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_BannerTooltipView__battleController", 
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

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "eventInfo", 
    "getEventInfoType", 
    "getModeState", 
    "getPerformanceRisk", 
    "getTime", 
    "setModeState", 
    "setPerformanceRisk", 
    "setTime"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.eventInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getEventInfoType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getPerformanceRisk

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.setModeState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.setPerformanceRisk

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.setTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BattleRoyaleModeState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "CeasefireAllServers", 
    "CeasefireCurrentServer", 
    "Finished", 
    "Regular", 
    "Unavailable", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BattleRoyalePerfProblems

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "HIGH_RISK", 
    "LOW_RISK", 
    "MEDIUM_RISK"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 47, 
  "attribute_names": [
    "TOKEN_QUEST_ID", 
    "fightClick", 
    "getBRCoinBalance", 
    "getBrCommanderSkills", 
    "getCurrentSubModeID", 
    "getEndTime", 
    "getModeState", 
    "getPerformanceGroup", 
    "getProgressionPointsTableData", 
    "getQuests", 
    "getSTPCoinBalance", 
    "getStartTime", 
    "getStats", 
    "getStpCoinsPerPlace", 
    "getTimeLeftTillCycleEnd", 
    "getTournamentBannerData", 
    "getVehicleEquipment", 
    "getVehicleShells", 
    "hasDailyBonus", 
    "isActive", 
    "isBattlePassAvailable", 
    "isBattleRoyaleMode", 
    "isDailyQuestsRefreshAvailable", 
    "isEnabled", 
    "isGeneralHangarEntryPoint", 
    "isInBattleRoyaleSquad", 
    "isInRandomSquadSubMode", 
    "isStPatrick", 
    "isTournamentBannerEnabled", 
    "onBalanceUpdated", 
    "onEntryPointUpdated", 
    "onPrimeTimeStatusUpdated", 
    "onStatusTick", 
    "onSubModeUpdated", 
    "onTournamentBannerStateChanged", 
    "onUpdated", 
    "onWidgetUpdate", 
    "openInfoPageWindow", 
    "selectRandomBattle", 
    "selectRoyaleBattle", 
    "selectSubModeBattle", 
    "setCurrentSubModeID", 
    "setDefaultHangarEntryPoint", 
    "showIntroVideo", 
    "showIntroWindow"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.PerformanceRisk

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewFlags"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl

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

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings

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

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings"
}

### battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.setEventInfo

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

- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getPerformanceRisk (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.getTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.setModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.setPerformanceRisk (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.setTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BannerTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BattleRoyaleModeState — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.BattleRoyalePerfProblems — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.PerformanceRisk — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewFlags — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewFlags.getViewType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings — DECLARES_METHOD → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.banner_tooltip_view — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:04Z | runtime_introspection | Read-only REPL inventory: 79 symbols and 81 relationships.
