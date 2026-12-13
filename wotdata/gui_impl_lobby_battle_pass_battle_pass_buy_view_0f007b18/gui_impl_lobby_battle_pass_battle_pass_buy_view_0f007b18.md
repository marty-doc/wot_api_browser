# gui.impl.lobby.battle_pass.battle_pass_buy_view runtime API

- Module: gui.impl.lobby.battle_pass.battle_pass_buy_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:23:07Z
- Symbols: 203
- Resources: 0

## Runtime symbols

### gui.impl.lobby.battle_pass.battle_pass_buy_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "BattlePassBuyViewModel", 
    "BattlePassBuyer", 
    "BattlePassEvent", 
    "BuyChapterModel", 
    "BuyPassPresenter", 
    "ChapterState", 
    "EVENT_BUS_SCOPE", 
    "IBattlePassController", 
    "IWalletController", 
    "R", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "generatePackage", 
    "logging", 
    "packBonusModelAndTooltipData", 
    "replaceNoneKwargsModel", 
    "showBattlePass", 
    "showBuyBattlePassOverlay"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "BUY_STATE", 
    "REWARDS_STATE", 
    "_initialize", 
    "getChapters", 
    "getChaptersType", 
    "getIsLogoBg", 
    "getIsShopOfferAvailable", 
    "getIsWalletAvailable", 
    "getPackageType", 
    "getRewardsType", 
    "getShopOfferDiscount", 
    "getState", 
    "onBuyClick", 
    "onChangePurchaseWithLevels", 
    "onCloseClick", 
    "onShopOfferClick", 
    "onShowRewardsClick", 
    "package", 
    "rewards", 
    "setChapters", 
    "setIsLogoBg", 
    "setIsShopOfferAvailable", 
    "setIsWalletAvailable", 
    "setShopOfferDiscount", 
    "setState"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChapters

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChaptersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsLogoBg

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsShopOfferAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsWalletAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getPackageType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getRewardsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getShopOfferDiscount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.package

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.rewards

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setChapters

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsLogoBg

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsShopOfferAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsWalletAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setShopOfferDiscount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_BattlePassBuyer__battlePass", 
    "_BattlePassBuyer__buyBattlePass", 
    "_BattlePassBuyer__buyBattlePassLevels", 
    "_BattlePassBuyer__buyBattlePassWithLevels", 
    "_BattlePassBuyer__itemsCache", 
    "_BattlePassBuyer__soundEventChecker", 
    "buyBP", 
    "buyBPWithLevels", 
    "buyLevels"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePass

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBP

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBPWithLevels

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyLevels

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "AWARD_VIEW_CLOSE", 
    "BUYING_THINGS", 
    "ON_FINISH_BATTLE_PASS_PURCHASE", 
    "ON_PAUSE", 
    "ON_PREVIEW_PROGRESSION_STYLE_CLOSE", 
    "ON_PURCHASE_LEVELS"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getChapterID", 
    "getHasStarterPack", 
    "getIsExtra", 
    "setChapterID", 
    "setHasStarterPack", 
    "setIsExtra"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getHasStarterPack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getIsExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setChapterID

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setHasStarterPack

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setIsExtra

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_BuyPassPresenter__battlePass", 
    "_BuyPassPresenter__changeWithLevels", 
    "_BuyPassPresenter__clearTooltips", 
    "_BuyPassPresenter__isShopOfferAvailable", 
    "_BuyPassPresenter__onBattlePassSettingsChanged", 
    "_BuyPassPresenter__onBuyBPCallback", 
    "_BuyPassPresenter__onBuyBattlePassClick", 
    "_BuyPassPresenter__onBuying", 
    "_BuyPassPresenter__onFinishPurchase", 
    "_BuyPassPresenter__onLevelUp", 
    "_BuyPassPresenter__onShopOfferClick", 
    "_BuyPassPresenter__onWalletChanged", 
    "_BuyPassPresenter__setGeneralFields", 
    "_BuyPassPresenter__setMainChapters", 
    "_BuyPassPresenter__setPrevBuyState", 
    "_BuyPassPresenter__setSelectedPackage", 
    "_BuyPassPresenter__showBuy", 
    "_BuyPassPresenter__showRewards", 
    "_BuyPassPresenter__update", 
    "_BuyPassPresenter__updateDetailRewards", 
    "_BuyPassPresenter__updateState", 
    "_BuyPassPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_onLoading", 
    "activate", 
    "deactivate", 
    "getTooltipData", 
    "onExtraChapterExpired", 
    "updateInitialData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__changeWithLevels

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__clearTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__isShopOfferAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBattlePassSettingsChanged

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBPCallback

- Kind: method
- Signature: (self, result)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBattlePassClick

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuying

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onFinishPurchase

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onLevelUp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onShopOfferClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onWalletChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setGeneralFields

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setMainChapters

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setPrevBuyState

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setSelectedPackage

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showBuy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateDetailRewards

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.activate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.deactivate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.getTooltipData

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.onExtraChapterExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.updateInitialData

- Kind: method
- Signature: (self, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTIVE", 
    "COMPLETED", 
    "NOT_STARTED", 
    "PAUSED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.EVENT_BUS_SCOPE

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

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.activateChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.canChooseAnyReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getBattlePassCost

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterExpiration

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIndex

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterLevelInterval

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterRemainingTime

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStarterPack

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterState

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStyleProgress

- Kind: method
- Signature: (self, chapter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterToTankmenScreen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCompletedCyclesCount

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentCollectionId

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevelWithPostProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getExtraChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreeFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreePoints

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFullChapterPoints

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getHolidayChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelByPoints

- Kind: method
- Signature: (self, chapterID, points)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelPoints

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelProgression

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelsConfig

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMainChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMaxLevelInChapter

- Kind: method
- Signature: (self, chapterId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardsIter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPackedAwardsInterval

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPaidFinalRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattlePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattleRoyalePoints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsDiffForVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsInChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPostProgressionChapterID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getProgressionByPoints

- Kind: method
- Signature: (self, chapterID, points, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRegularChapterIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardLogic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardTypes

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonFinishTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonNum

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSingleAward

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialTankmen

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicleCapBonus

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getStylesConfig

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSupportedArenaBonusTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenEntitlements

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreenID

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreens

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleCapBonus

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleProgression

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVisibleGameModes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasActiveChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasAnyOfferGiftToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasExtra

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasMaxPointsOnVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isAllMainChaptersBought

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isBought

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterActive

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterCompleted

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterExists

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChooseRewardEnabled

- Kind: method
- Signature: (self, awardType, chapterId, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isDisabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isExtraChapter

- Kind: method
- Signature: (self, chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isFinalLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isGameModeEnabled

- Kind: method
- Signature: (self, arenaBonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isHoliday

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isNeedToTakeReward

- Kind: method
- Signature: (self, chapterId, awardType, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isOfferEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPostProgressionActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isProgressionOnVehiclePossible

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRareLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRegularProgressionCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonStarted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSpecialVehicle

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isValidBattleType

- Kind: method
- Signature: (self, prbEntity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVoicedTankman

- Kind: method
- Signature: (self, tankmanGroupName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.replaceOfferByReward

- Kind: method
- Signature: (self, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeAllRewards

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeRewardForLevel

- Kind: method
- Signature: (self, chapterID, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.tankmenCacheUpdate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent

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

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.generatePackage

- Kind: function
- Signature: (chapterID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.packBonusModelAndTooltipData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.showBattlePass

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.battle_pass.battle_pass_buy_view.showBuyBattlePassOverlay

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

- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getChaptersType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsLogoBg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsShopOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getPackageType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getShopOfferDiscount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsLogoBg (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsShopOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setIsWalletAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setShopOfferDiscount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.setState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.package (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel.rewards (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePass (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer._BattlePassBuyer__buyBattlePassWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBP (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyBPWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer.buyLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassBuyer — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BattlePassEvent — INHERITS → gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getHasStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.getIsExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setHasStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel.setIsExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyChapterModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__changeWithLevels (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__clearTooltips (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__isShopOfferAvailable (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBattlePassSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBPCallback (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuyBattlePassClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onBuying (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onFinishPurchase (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onLevelUp (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onShopOfferClick (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__onWalletChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setGeneralFields (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setMainChapters (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setPrevBuyState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__setSelectedPackage (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showBuy (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__showRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__update (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateDetailRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._BuyPassPresenter__updateState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._getListeners (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.activate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.deactivate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.onExtraChapterExpired (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.updateInitialData (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.BuyPassPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ChapterState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getState (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isBought (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPaused (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVisible (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IBattlePassController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_METHOD → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — DECLARES_PROPERTY → gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.battle_pass.battle_pass_buy_view.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.battle_pass.battle_pass_buy_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.battle_pass.battle_pass_buy_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.battle_pass.battle_pass_buy_view — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:53:59Z | runtime_introspection | Read-only REPL inventory: 203 symbols and 199 relationships.
