# gui.impl.dialogs.sub_views.top_right.money_balance runtime API

- Module: gui.impl.dialogs.sub_views.top_right.money_balance
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:20:40Z
- Symbols: 90
- Resources: 0

## Runtime symbols

### gui.impl.dialogs.sub_views.top_right.money_balance

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "Currency", 
    "CurrencyType", 
    "DialogTemplateTooltip", 
    "IItemsCache", 
    "IWalletController", 
    "MoneyBalance", 
    "MoneyBalanceViewModel", 
    "NO_WGM_TOOLTIP_DATA", 
    "R", 
    "SimpleTooltipContent", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "backport", 
    "createBackportTooltipContent", 
    "dependency", 
    "g_clientUpdateManager", 
    "getCurrencyTooltipAlias", 
    "partial", 
    "typing"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency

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

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency.convertExternal

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.Currency"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyExternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.Currency"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyInternalName

- Kind: method
- Signature: (cls, currencyName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.Currency"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "ELITEXP", 
    "EQUIPCOIN", 
    "FREEXP", 
    "GOLD", 
    "XP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_DialogTemplateTooltip__isBackportTooltip", 
    "_DialogTemplateTooltip__tooltipFactory", 
    "_DialogTemplateTooltip__updateTooltipType", 
    "_DialogTemplateTooltip__viewModel", 
    "dispose", 
    "initialize", 
    "isBackportTooltip", 
    "tooltipFactory"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.initialize

- Kind: method
- Signature: (self, viewModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.isBackportTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.tooltipFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache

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

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController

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

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.componentsStatuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isNotAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isSyncing

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.status

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_MoneyBalance__WGMAvailableTooltipFactory", 
    "_MoneyBalance__WGMNotAvailableTooltipFactory", 
    "_MoneyBalance__setStats", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_currenciesList", 
    "_finalize", 
    "_initTooltips", 
    "_itemsCache", 
    "_moneyChangeHandler", 
    "_onLoading", 
    "_stats", 
    "_tooltips", 
    "_updateModel", 
    "_wallet", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory

- Kind: method
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__setStats

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._initTooltips

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._moneyChangeHandler

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._updateModel

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_initialize", 
    "creditsTooltip", 
    "crystalsTooltip", 
    "equipCoinTooltip", 
    "freeExpTooltip", 
    "getCredits", 
    "getCreditsTooltipType", 
    "getCrystals", 
    "getCrystalsTooltipType", 
    "getEquipCoin", 
    "getEquipCoinTooltipType", 
    "getFreeExp", 
    "getFreeExpTooltipType", 
    "getGold", 
    "getGoldTooltipType", 
    "getIsWGMAvailable", 
    "goldTooltip", 
    "setCredits", 
    "setCrystals", 
    "setEquipCoin", 
    "setFreeExp", 
    "setGold", 
    "setIsWGMAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.creditsTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.crystalsTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.equipCoinTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.freeExpTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCredits

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCreditsTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystalsTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoinTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExp

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExpTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGold

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGoldTooltipType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getIsWGMAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.goldTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCredits

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCrystals

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setEquipCoin

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setFreeExp

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setGold

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setIsWGMAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent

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
    "frameworks.wulf.view.view.View"
  ]
}

### gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent._onLoading

- Kind: method
- Signature: (self, header, body, note, alert)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl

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

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings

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

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.createBackportTooltipContent

- Kind: function
- Signature: (specialAlias=, specialArgs=, isSpecial=True, tooltip=, tooltipData=, isWulfTooltip=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.sub_views.top_right.money_balance.g_clientUpdateManager

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.impl.dialogs.sub_views.top_right.money_balance.getCurrencyTooltipAlias

- Kind: function
- Signature: (currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.dialogs.sub_views.top_right.money_balance.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.dialogs.sub_views.top_right.money_balance.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.Currency.convertExternal (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.Currency — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip._DialogTemplateTooltip__updateTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.dispose (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.isBackportTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip.tooltipFactory (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.DialogTemplateTooltip — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.fini (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.init (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.update (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.items (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController.status (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.IWalletController — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel._initialize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCredits (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCreditsTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystals (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getCrystalsTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoin (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getEquipCoinTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExp (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getFreeExpTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGold (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getGoldTooltipType (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.getIsWGMAvailable (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCredits (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setCrystals (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setEquipCoin (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setFreeExp (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setGold (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.setIsWGMAvailable (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.creditsTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.crystalsTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.equipCoinTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.freeExpTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel.goldTooltip (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalanceViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__WGMNotAvailableTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._MoneyBalance__setStats (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._initTooltips (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._moneyChangeHandler (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance._updateModel (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.MoneyBalance — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent.viewModel (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.SimpleTooltipContent — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings — DECLARES_METHOD → gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.clear (Runtime class dictionary)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.flags (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.model (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings — DECLARES_PROPERTY → gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.dialogs.sub_views.top_right.money_balance.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.sub_views.top_right.money_balance — EXPOSES_RUNTIME_INSTANCE → gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.impl.dialogs.sub_views.top_right.money_balance — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.top_right.money_balance — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.sub_views.top_right.money_balance — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:47:41Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 92 relationships.
- 2026-12-13T12:20:40Z | runtime_introspection | Read-only REPL inventory: 90 symbols and 92 relationships.
