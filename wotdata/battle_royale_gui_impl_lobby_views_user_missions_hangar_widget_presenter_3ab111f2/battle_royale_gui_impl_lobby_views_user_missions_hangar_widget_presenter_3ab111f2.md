# battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter runtime API

- Module: battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:52Z
- Symbols: 94
- Resources: 0

## Runtime symbols

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "BattleRoyaleEventShopPresenter", 
    "BattleRoyaleOverlapCtrlMixin", 
    "EventShopModel", 
    "IBattleRoyaleController", 
    "IItemsCache", 
    "R", 
    "ShopButtonTooltipView", 
    "TooltipPositionerMixin", 
    "UserMissionChildPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "getSteelHunterProductsUrl", 
    "showShop"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "GROUP", 
    "_BattleRoyaleEventShopPresenter__battleRoyaleController", 
    "_BattleRoyaleEventShopPresenter__itemsCache", 
    "_BattleRoyaleEventShopPresenter__onOpenShop", 
    "_BattleRoyaleEventShopPresenter__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter", 
    "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin", 
    "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._onLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_onVisibleRouteChanged"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged

- Kind: method
- Signature: (self, routeInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getBalance", 
    "getIsWGMoneyAvailable", 
    "openShop", 
    "setBalance", 
    "setIsWGMoneyAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getIsWGMoneyAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setBalance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setIsWGMoneyAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.fightClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBRCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBrCommanderSkills

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getCurrentSubModeID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getEndTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getModeState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getPerformanceGroup

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getProgressionPointsTableData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getSTPCoinBalance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStpCoinsPerPlace

- Kind: method
- Signature: (self, place)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTournamentBannerData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleEquipment

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleShells

- Kind: method
- Signature: (self, vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.hasDailyBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattlePassAvailable

- Kind: method
- Signature: (self, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattleRoyaleMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInBattleRoyaleSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInRandomSquadSubMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isStPatrick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isTournamentBannerEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.openInfoPageWindow

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRandomBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRoyaleBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectSubModeBattle

- Kind: method
- Signature: (self, selectedSubModeID, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setCurrentSubModeID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroVideo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroWindow

- Kind: method
- Signature: (ctx=, parent=, guiLoader=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Kind: method
- Signature: (self, uniqueID, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "GROUP", 
    "_notifyVisibilityChanged", 
    "_widgetService", 
    "isVisible"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter._notifyVisibilityChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent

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

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent"
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.getSteelHunterProductsUrl

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.showShop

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

- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__onOpenShop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._BattleRoyaleEventShopPresenter__update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getCallbacks (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — INHERITS → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.overlap_ctrl.BattleRoyaleOverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.presenters.base_child_presenter.UserMissionChildPresenter (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — INHERITS → gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleEventShopPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin._onVisibleRouteChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.BattleRoyaleOverlapCtrlMixin — INHERITS → gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl.OverlapCtrlMixin (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.getIsWGMoneyAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel.setIsWGMoneyAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.EventShopModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.fightClick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBRCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getBrCommanderSkills (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getEndTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getModeState (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getPerformanceGroup (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getProgressionPointsTableData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getSTPCoinBalance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStartTime (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStats (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getStpCoinsPerPlace (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTimeLeftTillCycleEnd (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getTournamentBannerData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleEquipment (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.getVehicleShells (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.hasDailyBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isActive (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattlePassAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isBattleRoyaleMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isGeneralHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInBattleRoyaleSquad (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isInRandomSquadSubMode (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isStPatrick (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.openInfoPageWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRandomBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectRoyaleBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.selectSubModeBattle (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setCurrentSubModeID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.setDefaultHangarEntryPoint (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroVideo (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.showIntroWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController.isTournamentBannerEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IBattleRoyaleController — INHERITS → skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.items (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView.viewModel (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ShopButtonTooltipView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.TooltipPositionerMixin — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter._notifyVisibilityChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter.isVisible (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.UserMissionChildPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._constructChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._getRoot (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._initChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._registerChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._setChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.prepare (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_METHOD → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependencies (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — DECLARES_PROPERTY → battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent.dependents (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.user_missions.hangar_widget.presenters.event_shop_presenter — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:08Z | runtime_introspection | Read-only REPL inventory: 94 symbols and 96 relationships.
