# gui.impl.lobby.exchange.discount_info_tooltip runtime API

- Module: gui.impl.lobby.exchange.discount_info_tooltip
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:24:00Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### gui.impl.lobby.exchange.discount_info_tooltip

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "CurrencyType", 
    "DiscountInfoTooltip", 
    "EVENT_BUS_SCOPE", 
    "EXCHANGE_RATE_NAME_TO_CURRENCIES", 
    "ExchangeDiscountTooltipModel", 
    "ExchangeRate", 
    "ExchangeRateShowFormat", 
    "IExchangeRatesWithDiscountsProvider", 
    "LimitedDiscountInfoTooltip", 
    "LimitedExchangeDiscountTooltipModel", 
    "MAX_SHOW_DISCOUNTS_INDEX", 
    "R", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_logger", 
    "dependency", 
    "events", 
    "fillAllDiscountsModel", 
    "getAllLimitedDiscountsAmount", 
    "logging", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "CREDITS", 
    "FREEXP", 
    "GOLD", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_DiscountInfoTooltip__exchangeRateProvider", 
    "_DiscountInfoTooltip__updateData", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "_update", 
    "commonRate", 
    "defaultRate", 
    "discount", 
    "exchangeRate", 
    "personalDiscountRate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._DiscountInfoTooltip__updateData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.commonRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.defaultRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.discount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.exchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.personalDiscountRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.EVENT_BUS_SCOPE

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

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "commonExchangeRate", 
    "defaultExchangeRate", 
    "getCommonExchangeRateType", 
    "getCurrencyTypeFrom", 
    "getCurrencyTypeTo", 
    "getDefaultExchangeRateType", 
    "getIsTemporary", 
    "getPersonalExchangeRateType", 
    "personalExchangeRate", 
    "setCurrencyTypeFrom", 
    "setCurrencyTypeTo", 
    "setIsTemporary"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.commonExchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.defaultExchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCommonExchangeRateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeFrom

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeTo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getDefaultExchangeRateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getIsTemporary

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getPersonalExchangeRateType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.personalExchangeRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeFrom

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeTo

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setIsTemporary

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ExchangeRate(goldRateValue, resourceRateValue)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "goldRateValue", 
    "resourceRateValue"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ExchangeRate object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ExchangeRate object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.goldRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.resourceRateValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "COEFFICIENT", 
    "INTEGER", 
    "LIMITED", 
    "TEMPORARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.exchange

- Kind: method
- Signature: (self, currency, toCurrency, amount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.get

- Kind: method
- Signature: (self, rateType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.goldToCredits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_LimitedDiscountInfoTooltip__updateSelectedAmount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getListeners", 
    "_update", 
    "commonRate", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.commonRate

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getAllDiscountsLimitsAmount", 
    "getDiscounts", 
    "getDiscountsType", 
    "setAllDiscountsLimitsAmount", 
    "setDiscounts"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.exchange.exchange_discount_tooltip_model.ExchangeDiscountTooltipModel"
  ]
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getAllDiscountsLimitsAmount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscounts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscountsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setAllDiscountsLimitsAmount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setDiscounts

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel"
}

### gui.impl.lobby.exchange.discount_info_tooltip.MAX_SHOW_DISCOUNTS_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags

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

### gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl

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

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings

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

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

### gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings"
}

### gui.impl.lobby.exchange.discount_info_tooltip._logger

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

### gui.impl.lobby.exchange.discount_info_tooltip.fillAllDiscountsModel

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.discount_info_tooltip.getAllLimitedDiscountsAmount

- Kind: function
- Signature: (allDiscounts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.impl.lobby.exchange.discount_info_tooltip.replaceNoneKwargsModel

- Kind: function
- Signature: (func)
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

- gui.impl.lobby.exchange.discount_info_tooltip.CurrencyType — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._DiscountInfoTooltip__updateData (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._getEvents (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.defaultRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.discount (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.exchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.personalDiscountRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCommonExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeFrom (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getCurrencyTypeTo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getDefaultExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getIsTemporary (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.getPersonalExchangeRateType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeFrom (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setCurrencyTypeTo (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.setIsTemporary (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.commonExchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.defaultExchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel.personalExchangeRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeDiscountTooltipModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRateShowFormat — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._asdict (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._make (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate._replace (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.goldRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate.resourceRateValue (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ExchangeRate — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.IExchangeRatesWithDiscountsProvider — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._LimitedDiscountInfoTooltip__updateSelectedAmount (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._getListeners (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip._update (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.commonRate (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedDiscountInfoTooltip — INHERITS → gui.impl.lobby.exchange.discount_info_tooltip.DiscountInfoTooltip (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getAllDiscountsLimitsAmount (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.getDiscountsType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setAllDiscountsLimitsAmount (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel.setDiscounts (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.LimitedExchangeDiscountTooltipModel — INHERITS → gui.impl.gen.view_models.views.lobby.exchange.exchange_discount_tooltip_model.ExchangeDiscountTooltipModel (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags.getViewType (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings — DECLARES_METHOD → gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings — DECLARES_PROPERTY → gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.exchange.discount_info_tooltip.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.exchange.discount_info_tooltip — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.exchange.discount_info_tooltip — IMPORTS → gui.shared.events (Runtime module namespace reference)
- gui.impl.lobby.exchange.discount_info_tooltip — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.exchange.discount_info_tooltip — IMPORTS → logging (Runtime module namespace reference)
- gui.impl.lobby.exchange.discount_info_tooltip — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:58:56Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 83 relationships.
