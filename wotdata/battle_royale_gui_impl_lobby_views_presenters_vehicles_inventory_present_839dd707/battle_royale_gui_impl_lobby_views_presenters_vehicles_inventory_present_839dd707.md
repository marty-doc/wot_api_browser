# battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:51Z
- Symbols: 157
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BattleRoyaleVehiclesInventoryPresenter", 
    "CACHE_SYNC_REASON", 
    "CoinType", 
    "IBattleRoyaleController", 
    "ICustomizationService", 
    "IItemsCache", 
    "IRentalsController", 
    "R", 
    "VehicleTooltipView", 
    "VehiclesInventoryModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "g_currentVehicle", 
    "g_prbCtrlEvents", 
    "json", 
    "typing", 
    "viewvalues"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_BattleRoyaleVehiclesInventoryPresenter__brController", 
    "_BattleRoyaleVehiclesInventoryPresenter__customizationService", 
    "_BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus", 
    "_BattleRoyaleVehiclesInventoryPresenter__itemsCache", 
    "_BattleRoyaleVehiclesInventoryPresenter__onCacheResync", 
    "_BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged", 
    "_BattleRoyaleVehiclesInventoryPresenter__rentalsCtrl", 
    "_BattleRoyaleVehiclesInventoryPresenter__setItem", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle", 
    "_BattleRoyaleVehiclesInventoryPresenter__setupVehicles", 
    "_BattleRoyaleVehiclesInventoryPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_toModelItem", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus

- Kind: method
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle

- Kind: method
- Signature: (self, vehId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem

- Kind: method
- Signature: (self, model, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles

- Kind: method
- Signature: (self, model, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._toModelItem

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CACHE_SYNC_REASON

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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType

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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.buyItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.changeStyleProgressionLevelPreview

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.closeCustomization

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.createCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.destroyCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getAnchorParams

- Kind: method
- Signature: (self, areaId, slotId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCamouflages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentProgressionStyleLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCustomOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Kind: method
- Signature: (self, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getHightlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByCD

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByID

- Kind: method
- Signature: (self, itemTypeID, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemCDByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPaints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPointForRegionLeaderLine

- Kind: method
- Signature: (self, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getQuestsForProgressionItem

- Kind: method
- Signature: (self, itemCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getSelectionMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyleItemByQuestID

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getTypedItemsByCDs

- Kind: method
- Signature: (self, itemTypeID, itemCDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.highlightRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isOver3dScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isProgressionQuests

- Kind: method
- Signature: (self, eventID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isRegionSelected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isStyleInstalled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.lastAppliedSeason

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.removeAdditionalProgressionData

- Kind: method
- Signature: (outfit, style, vehCD, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resetHighlighting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resumeHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.saveLastWrittenDataFromCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.selectRegions

- Kind: method
- Signature: (self, regionsMask)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.sellItem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFenabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFparams

- Kind: method
- Signature: (self, params)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectHighlighting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectingRegionEnabled

- Kind: method
- Signature: (self, enable)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.showCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.startHighlighter

- Kind: method
- Signature: (self, mode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.stopHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.suspendHighlighter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.tryOnOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache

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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.filterRentPackages

- Kind: method
- Signature: (self, rentPrices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPackagesInfo

- Kind: method
- Signature: (self, rentPrices, currentRentInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPriceOfPackage

- Kind: method
- Signature: (self, vehicle, rentType, packageID, package)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_VehicleTooltipView__brController", 
    "_VehicleTooltipView__fillModel", 
    "_VehicleTooltipView__fillStats", 
    "_VehicleTooltipView__fillStatus", 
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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStatus

- Kind: method
- Signature: (self, vehicle, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_VEHICLE_ID", 
    "_initialize", 
    "getCurrentVehicleIntCD", 
    "getCurrentVehicleInventoryId", 
    "getVehicles", 
    "getVehiclesType", 
    "onSelect", 
    "setCurrentVehicleIntCD", 
    "setCurrentVehicleInventoryId", 
    "setVehicles"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehiclesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setVehicles

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.viewvalues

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

- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__getVehicleStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onCacheResync (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onSelectVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onUpdateVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__onVehicleClientStateChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupCurrentVehicle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__setupVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._BattleRoyaleVehiclesInventoryPresenter__updateModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter._toModelItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.BattleRoyaleVehiclesInventoryPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CACHE_SYNC_REASON — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.CoinType — INHERITS → enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.buyItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.closeCustomization (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.createCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.destroyCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getAnchorParams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCamouflages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getHightlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPaints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getSelectionMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getStyles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.highlightRegions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isRegionSelected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resetHighlighting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.selectRegions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.sellItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFenabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setDOFparams (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.showCustomization (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.startHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.stopHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.isOver3dScene (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ICustomizationService — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.filterRentPackages (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.IRentalsController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._VehicleTooltipView__fillStatus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehicleTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getCurrentVehicleInventoryId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.getVehiclesType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleIntCD (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setCurrentVehicleInventoryId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel.setVehicles (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.VehiclesInventoryModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter — IMPORTS → json (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.presenters.vehicles_inventory_presenter — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:07Z | runtime_introspection | Read-only REPL inventory: 157 symbols and 159 relationships.
