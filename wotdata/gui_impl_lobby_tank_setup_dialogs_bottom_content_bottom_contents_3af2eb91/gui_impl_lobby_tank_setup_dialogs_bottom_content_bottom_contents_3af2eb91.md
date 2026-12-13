# gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents runtime API

- Module: gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T23:03:03Z
- Symbols: 83
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "AmmunitionBuyBottomContent", 
    "BaseDealPanel", 
    "BaseSubModelView", 
    "BuyPriceModelBuilder", 
    "IItemsCache", 
    "Money", 
    "NeedRepairBottomContent", 
    "PriceBottomContent", 
    "VehicleAutoRepairProcessor", 
    "canBuyWithGoldExchange", 
    "decorators", 
    "dependency"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel._updateDisabled

- Kind: method
- Signature: (cls, prices, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.addItem

- Kind: method
- Signature: (cls, vehicle, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.removeItem

- Kind: method
- Signature: (cls, item, prices)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateAutoRenewalState

- Kind: method
- Signature: (cls, interactor, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateDealPanelPrice

- Kind: method
- Signature: (cls, vehicle, items, dealPanelModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.isLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.update

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder._createPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceItemModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceModel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache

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

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__convert

- Kind: method
- Signature: (self, function, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__getCurrenciesIterator

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._copy

- Kind: method
- Signature: (cls, **values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._setValue

- Kind: method
- Signature: (cls, values, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.apply

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.bpcoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.credits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.crystal

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.currencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.equipCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.eventCoin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.exchange

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.extractMoneyDict

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.get

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getCurrency

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getPositive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSetCurrencies

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getShortage

- Kind: method
- Signature: (self, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSignValue

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.gold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.hasMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCompound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCurrencyDefined

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isSet

- Kind: method
- Signature: (self, currency)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.items

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iterallitems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iteritems

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFrom

- Kind: method
- Signature: (cls, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFromMoneyTuple

- Kind: method
- Signature: (cls, moneyTuple)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeMoney

- Kind: method
- Signature: (cls, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replace

- Kind: method
- Signature: (self, currency, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replaceAll

- Kind: method
- Signature: (self, values)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toAbs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDictsList

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toMoneyTuple

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toNonNegative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toSignDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_NeedRepairBottomContent__updateAutoRepair", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_removeListeners", 
    "processAutoRepair", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._addListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._removeListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.processAutoRepair

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_PriceBottomContent__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent"
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.VehicleAutoRepairProcessor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.canBuyWithGoldExchange

- Kind: function
- Signature: (price, money, exchangeRate)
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

- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.AmmunitionBuyBottomContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseDealPanel — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BaseSubModelView — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.BuyPriceModelBuilder — INHERITS → gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__convert (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money._setValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.apply (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.copy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.exchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.extractMoneyDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.get (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getCurrency (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getPositive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSetCurrencies (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getShortage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.getSignValue (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.hasMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCompound (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isCurrencyDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isDefined (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.isSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.items (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iterallitems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.iteritems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFrom (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.makeMoney (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replace (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.replaceAll (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toAbs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toDictsList (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toMoneyTuple (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toNonNegative (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.toSignDict (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.bpcoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.credits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.crystal (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.currencies (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.equipCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.eventCoin (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — DECLARES_PROPERTY → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money.gold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.Money — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._NeedRepairBottomContent__updateAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.processAutoRepair (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.NeedRepairBottomContent — INHERITS → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent — DECLARES_METHOD → gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.PriceBottomContent — INHERITS → gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents.VehicleAutoRepairProcessor — INHERITS → gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents — IMPORTS → gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.dialogs.bottom_content.bottom_contents — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T23:03:03Z | runtime_introspection | Read-only REPL inventory: 83 symbols and 84 relationships.
